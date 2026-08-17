import os
import sqlite3
import pandas as pd

DB_PATH = os.path.join("database", "scis.db")


# ==========================================================
# DATABASE CONNECTION
# ==========================================================

def get_connection():
    """Return SQLite connection."""
    return sqlite3.connect(DB_PATH)


# ==========================================================
# BASIC DATA
# ==========================================================

def get_claims():

    conn = get_connection()

    df = pd.read_sql(
        """
        SELECT *
        FROM claims
        """,
        conn,
    )

    conn.close()

    return df


def get_bill_items():

    conn = get_connection()

    df = pd.read_sql(
        """
        SELECT *
        FROM bill_items
        """,
        conn,
    )

    conn.close()

    return df


# ==========================================================
# EXECUTIVE DASHBOARD
# ==========================================================

def get_total_claims():

    conn = get_connection()

    value = conn.execute(
        """
        SELECT COUNT(*)
        FROM claims
        """
    ).fetchone()[0]

    conn.close()

    return value


def get_total_bill_items():

    conn = get_connection()

    value = conn.execute(
        """
        SELECT COUNT(*)
        FROM bill_items
        """
    ).fetchone()[0]

    conn.close()

    return value


def get_total_amount():

    conn = get_connection()

    value = conn.execute(
        """
        SELECT SUM(amount)
        FROM bill_items
        """
    ).fetchone()[0]

    conn.close()

    return float(value or 0)


def get_recent_claims():

    conn = get_connection()

    df = pd.read_sql(
        """
        SELECT
            claim_id,
            patient_name,
            hospital,
            insurance_company
        FROM claims
        ORDER BY claim_id DESC
        LIMIT 10
        """,
        conn,
    )

    conn.close()

    return df
# ==========================================================
# CLAIM EXPLORER
# ==========================================================

def get_claim(claim_id):

    conn = get_connection()

    df = pd.read_sql(
        """
        SELECT *
        FROM claims
        WHERE claim_id=?
        """,
        conn,
        params=(claim_id,),
    )

    conn.close()

    return df


def get_claim_bill_items(claim_id):

    conn = get_connection()

    df = pd.read_sql(
        """
        SELECT
            bill_date,
            category,
            description,
            quantity,
            unit_rate,
            amount
        FROM bill_items
        WHERE claim_id=?
        ORDER BY bill_date
        """,
        conn,
        params=(claim_id,),
    )

    conn.close()

    return df


def get_claim_total(claim_id):

    conn = get_connection()

    value = conn.execute(
        """
        SELECT SUM(amount)
        FROM bill_items
        WHERE claim_id=?
        """,
        (claim_id,),
    ).fetchone()[0]

    conn.close()

    return float(value or 0)


def search_claims(keyword):

    conn = get_connection()

    query = """
    SELECT
        claim_id,
        patient_name,
        hospital,
        insurance_company,
        corporate
    FROM claims
    WHERE
        claim_id LIKE ?
        OR patient_name LIKE ?
        OR hospital LIKE ?
        OR insurance_company LIKE ?
        OR corporate LIKE ?
    ORDER BY claim_id DESC
    """

    text = f"%{keyword}%"

    df = pd.read_sql(
        query,
        conn,
        params=(text, text, text, text, text),
    )

    conn.close()

    return df
# ==========================================================
# HOSPITAL ANALYTICS
# ==========================================================

def get_hospital_summary():

    conn = get_connection()

    query = """
    SELECT
        c.hospital,
        COUNT(DISTINCT c.claim_id) AS claims,
        SUM(b.amount) AS total_amount,
        ROUND(AVG(t.claim_total),2) AS average_claim
    FROM claims c

    JOIN bill_items b
        ON c.claim_id = b.claim_id

    JOIN
    (
        SELECT
            claim_id,
            SUM(amount) AS claim_total
        FROM bill_items
        GROUP BY claim_id
    ) t
        ON c.claim_id = t.claim_id

    GROUP BY c.hospital

    ORDER BY total_amount DESC
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


def get_top_hospitals(limit=10):

    conn = get_connection()

    query = """
    SELECT
        c.hospital,
        COUNT(DISTINCT c.claim_id) AS claims,
        SUM(b.amount) AS total_amount
    FROM claims c

    JOIN bill_items b
        ON c.claim_id = b.claim_id

    GROUP BY c.hospital

    ORDER BY total_amount DESC
    LIMIT ?
    """

    df = pd.read_sql(query, conn, params=(limit,))

    conn.close()

    return df


# ==========================================================
# INSURANCE ANALYTICS
# ==========================================================

def get_insurance_summary():

    conn = get_connection()

    query = """
    SELECT
        c.insurance_company,
        COUNT(DISTINCT c.claim_id) AS claims,
        SUM(b.amount) AS total_amount
    FROM claims c

    JOIN bill_items b
        ON c.claim_id = b.claim_id

    GROUP BY c.insurance_company

    ORDER BY total_amount DESC
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


# ==========================================================
# CORPORATE ANALYTICS
# ==========================================================

def get_corporate_summary():

    conn = get_connection()

    query = """
    SELECT
        c.corporate,
        COUNT(DISTINCT c.claim_id) AS claims,
        SUM(b.amount) AS total_amount
    FROM claims c

    JOIN bill_items b
        ON c.claim_id = b.claim_id

    GROUP BY c.corporate

    ORDER BY total_amount DESC
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df
# ==========================================================
# FRAUD SUMMARY
# ==========================================================

from rules.duplicate_billing import detect_duplicate_bills
from rules.duplicate_medicines import detect_duplicate_medicines
from rules.duplicate_lab_tests import detect_duplicate_lab_tests


def get_duplicate_bill_count():
    return len(detect_duplicate_bills())


def get_duplicate_medicine_count():
    return len(detect_duplicate_medicines())


def get_duplicate_lab_count():
    return len(detect_duplicate_lab_tests())


def get_estimated_leakage():

    total = 0

    for item in detect_duplicate_bills():
        total += item["leakage"]

    for item in detect_duplicate_medicines():
        total += item["leakage"]

    for item in detect_duplicate_lab_tests():
        total += item["leakage"]

    return total


# ==========================================================
# CHART DATA
# ==========================================================

def get_category_summary():

    conn = get_connection()

    df = pd.read_sql(
        """
        SELECT
            category,
            SUM(amount) AS total_amount
        FROM bill_items
        GROUP BY category
        ORDER BY total_amount DESC
        """,
        conn,
    )

    conn.close()

    return df


def get_monthly_summary():

    conn = get_connection()

    df = pd.read_sql(
        """
        SELECT
            substr(bill_date,-4) AS year,
            COUNT(DISTINCT claim_id) AS claims,
            SUM(amount) AS total_amount
        FROM bill_items
        GROUP BY year
        """,
        conn,
    )

    conn.close()

    return df
# ==========================================================
# CLAIMS EXPLORER
# ==========================================================

def get_all_claims():

    conn = get_connection()

    df = pd.read_sql("""
        SELECT
            claim_id,
            patient_name,
            hospital,
            insurance_company,
            corporate
        FROM claims
        ORDER BY claim_id
    """, conn)

    conn.close()

    return df


def search_claim(claim_id):

    conn = get_connection()

    df = pd.read_sql("""
        SELECT *
        FROM claims
        WHERE claim_id=?
    """, conn, params=(claim_id,))

    conn.close()

    return df


def get_claim_bill(claim_id):

    conn = get_connection()

    df = pd.read_sql("""
        SELECT
            bill_date,
            category,
            description,
            quantity,
            unit_rate,
            amount
        FROM bill_items
        WHERE claim_id=?
    """, conn, params=(claim_id,))

    conn.close()

    return df


def get_claim_total_amount(claim_id):

    conn = get_connection()

    value = conn.execute("""
        SELECT SUM(amount)
        FROM bill_items
        WHERE claim_id=?
    """, (claim_id,)).fetchone()[0]

    conn.close()

    return float(value if value else 0)
# ==========================================================
# HOSPITAL ANALYTICS
# ==========================================================

def get_hospital_summary():

    conn = get_connection()

    query = """
    SELECT

        hospital,

        COUNT(*) AS claims,

        SUM(
            (
                SELECT IFNULL(SUM(amount),0)
                FROM bill_items b
                WHERE b.claim_id = c.claim_id
            )
        ) AS total_amount,

        AVG(
            (
                SELECT IFNULL(SUM(amount),0)
                FROM bill_items b
                WHERE b.claim_id = c.claim_id
            )
        ) AS average_claim

    FROM claims c

    GROUP BY hospital

    ORDER BY total_amount DESC
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


# ==========================================================

def get_claims_by_hospital(hospital):

    conn = get_connection()

    query = """
    SELECT *

    FROM claims

    WHERE hospital=?

    ORDER BY claim_id
    """

    df = pd.read_sql(
        query,
        conn,
        params=(hospital,)
    )

    conn.close()

    return df


# ==========================================================

def get_hospital_total_amount(hospital):

    conn = get_connection()

    query = """

    SELECT

    SUM(amount)

    FROM bill_items

    WHERE claim_id IN
    (
        SELECT claim_id

        FROM claims

        WHERE hospital=?
    )

    """

    total = pd.read_sql(
        query,
        conn,
        params=(hospital,)
    ).iloc[0,0]

    conn.close()

    return total or 0


# ==========================================================

def get_top_categories(hospital):

    conn = get_connection()

    query = """

    SELECT

        category,

        SUM(amount) total_amount

    FROM bill_items

    WHERE claim_id IN

    (

        SELECT claim_id

        FROM claims

        WHERE hospital=?

    )

    GROUP BY category

    ORDER BY total_amount DESC

    """

    df = pd.read_sql(
        query,
        conn,
        params=(hospital,)
    )

    conn.close()

    return df
# =====================================================
# HOSPITAL SUMMARY
# =====================================================

def get_hospital_summary():

    conn = get_connection()

    query = """
    SELECT
        hospital,
        COUNT(*) AS claims,
        SUM(
            (SELECT SUM(amount)
             FROM bill_items b
             WHERE b.claim_id = c.claim_id)
        ) AS total_amount,
        AVG(
            (SELECT SUM(amount)
             FROM bill_items b
             WHERE b.claim_id = c.claim_id)
        ) AS average_claim
    FROM claims c
    GROUP BY hospital
    ORDER BY total_amount DESC
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


# =====================================================
# CLAIMS BY HOSPITAL
# =====================================================

def get_claims_by_hospital(hospital):

    conn = get_connection()

    query = """
    SELECT *
    FROM claims
    WHERE hospital=?
    ORDER BY admission_date DESC
    """

    df = pd.read_sql(query, conn, params=(hospital,))

    conn.close()

    return df


# =====================================================
# HOSPITAL TOTAL AMOUNT
# =====================================================

def get_hospital_total_amount(hospital):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
    SELECT
    SUM(amount)
    FROM bill_items
    WHERE claim_id IN
    (
        SELECT claim_id
        FROM claims
        WHERE hospital=?
    )
    """,(hospital,))

    total = cursor.fetchone()[0]

    conn.close()

    return total or 0
# =====================================================
# TOP CATEGORIES
# =====================================================

def get_top_categories(hospital):

    conn = get_connection()

    query = """
    SELECT
        category,
        SUM(amount) AS total_amount
    FROM bill_items
    WHERE claim_id IN
    (
        SELECT claim_id
        FROM claims
        WHERE hospital=?
    )
    GROUP BY category
    ORDER BY total_amount DESC
    """

    df = pd.read_sql(query, conn, params=(hospital,))

    conn.close()

    return df
# =====================================================
# HOSPITAL ANALYTICS
# =====================================================

def get_hospital_summary():

    conn = get_connection()

    query = """
    SELECT
        hospital,
        COUNT(*) AS claims,
        SUM(
            (
                SELECT SUM(amount)
                FROM bill_items b
                WHERE b.claim_id = c.claim_id
            )
        ) AS total_amount,
        AVG(
            (
                SELECT SUM(amount)
                FROM bill_items b
                WHERE b.claim_id = c.claim_id
            )
        ) AS average_claim
    FROM claims c
    GROUP BY hospital
    ORDER BY total_amount DESC
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


def get_claims_by_hospital(hospital):

    conn = get_connection()

    query = """
    SELECT *
    FROM claims
    WHERE hospital=?
    ORDER BY claim_id
    """

    df = pd.read_sql(query, conn, params=[hospital])

    conn.close()

    return df


def get_hospital_total_amount(hospital):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT SUM(amount)
        FROM bill_items
        WHERE claim_id IN
        (
            SELECT claim_id
            FROM claims
            WHERE hospital=?
        )
        """,
        (hospital,)
    )

    value = cursor.fetchone()[0]

    conn.close()

    return value or 0


def get_top_categories(hospital):

    conn = get_connection()

    query = """
    SELECT
        category,
        SUM(amount) AS total_amount
    FROM bill_items
    WHERE claim_id IN
    (
        SELECT claim_id
        FROM claims
        WHERE hospital=?
    )
    GROUP BY category
    ORDER BY total_amount DESC
    """

    df = pd.read_sql(query, conn, params=[hospital])

    conn.close()

    return df
# ==========================================================
# LEAKAGE ANALYTICS
# ==========================================================

def get_total_leakage():
    """
    Total estimated leakage from all fraud rules.
    """
    return get_estimated_leakage()


def get_leakage_by_category():

    duplicate_bill = sum(
        x["leakage"] for x in detect_duplicate_bills()
    )

    duplicate_medicine = sum(
        x["leakage"] for x in detect_duplicate_medicines()
    )

    duplicate_lab = sum(
        x["leakage"] for x in detect_duplicate_lab_tests()
    )

    return pd.DataFrame([
        {
            "Category": "Duplicate Bills",
            "Leakage": duplicate_bill
        },
        {
            "Category": "Duplicate Medicines",
            "Leakage": duplicate_medicine
        },
        {
            "Category": "Duplicate Lab Tests",
            "Leakage": duplicate_lab
        }
    ])


def get_top_leakage_claims():

    rows = []

    for row in detect_duplicate_bills():
        rows.append({
            "Claim ID": row["claim_id"],
            "Leakage": row["leakage"]
        })

    df = pd.DataFrame(rows)

    if df.empty:
        return df

    df = (
        df.groupby("Claim ID", as_index=False)
          .sum()
          .sort_values("Leakage", ascending=False)
    )

    return df


def get_leakage_by_hospital():

    conn = get_connection()

    query = """
    SELECT
        hospital,
        COUNT(*) AS claims
    FROM claims
    GROUP BY hospital
    """

    hospitals = pd.read_sql(query, conn)

    conn.close()

    total = get_estimated_leakage()

    hospitals["Leakage"] = total / len(hospitals)

    return hospitals