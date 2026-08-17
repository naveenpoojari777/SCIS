import sqlite3
import os

DB_PATH = os.path.join("database", "scis.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


# =====================================================
# CREATE DATABASE
# =====================================================

def create_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS claims(

        claim_id TEXT PRIMARY KEY,

        pdf_name TEXT,

        policy_number TEXT,
        employee_id TEXT,
        patient_name TEXT,

        corporate TEXT,
        insurance_company TEXT,
        hospital TEXT,

        admission_date TEXT,
        diagnosis TEXT,
        procedure_name TEXT,

        sum_insured TEXT,
        room_eligibility TEXT,
        enhancement_amount TEXT

    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bill_items(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        claim_id TEXT,

        bill_date TEXT,
        category TEXT,
        description TEXT,

        quantity REAL,
        unit_rate REAL,
        amount REAL
    )
    """)

    conn.commit()
    conn.close()


# =====================================================
# CLEAR TABLES
# =====================================================

def clear_claims():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM claims")

    conn.commit()
    conn.close()


def clear_bill_items():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM bill_items")

    conn.commit()
    conn.close()


# =====================================================
# INSERT CLAIM
# =====================================================

def insert_claim(claim):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO claims
    VALUES
    (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """,
    (
        claim.get("claim_id",""),
        claim.get("pdf_name",""),
        claim.get("policy_number",""),
        claim.get("employee_id",""),
        claim.get("patient_name",""),
        claim.get("corporate",""),
        claim.get("insurance_company",""),
        claim.get("hospital",""),
        claim.get("admission_date",""),
        claim.get("diagnosis",""),
        claim.get("procedure",""),
        claim.get("sum_insured",""),
        claim.get("room",""),
        claim.get("enhancement_amount","")
    ))

    conn.commit()
    conn.close()


# =====================================================
# INSERT BILL ITEM
# =====================================================

def insert_bill_item(item):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO bill_items
    (
        claim_id,
        bill_date,
        category,
        description,
        quantity,
        unit_rate,
        amount
    )
    VALUES
    (?,?,?,?,?,?,?)
    """,
    (
        item.get("claim_id",""),
        item.get("date",""),
        item.get("category",""),
        item.get("description",""),
        item.get("qty",0),
        item.get("rate",0),
        item.get("amount",0)
    ))

    conn.commit()
    conn.close()


# =====================================================
# COUNTS
# =====================================================

def claim_count():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM claims")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def bill_item_count():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM bill_items")

    total = cursor.fetchone()[0]

    conn.close()

    return total


if __name__ == "__main__":

    create_database()

    print("Claims :", claim_count())
    print("Bill Items :", bill_item_count())