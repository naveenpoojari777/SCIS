import sqlite3
import os
import pandas as pd

DB_PATH = os.path.join("database", "scis.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def total_claims():

    conn = get_connection()

    df = pd.read_sql(
        "SELECT COUNT(*) AS total FROM claims",
        conn
    )

    conn.close()

    return int(df.iloc[0]["total"])


def total_bill_items():

    conn = get_connection()

    df = pd.read_sql(
        "SELECT COUNT(*) AS total FROM bill_items",
        conn
    )

    conn.close()

    return int(df.iloc[0]["total"])


def total_claim_amount():

    conn = get_connection()

    df = pd.read_sql("""
        SELECT
        SUM(amount) AS total
        FROM bill_items
    """, conn)

    conn.close()

    return float(df.iloc[0]["total"])


def hospital_summary():

    conn = get_connection()

    df = pd.read_sql("""

        SELECT

            hospital,

            COUNT(*) AS claims

        FROM claims

        GROUP BY hospital

        ORDER BY claims DESC

    """, conn)

    conn.close()

    return df


def insurance_summary():

    conn = get_connection()

    df = pd.read_sql("""

        SELECT

            insurance_company,

            COUNT(*) AS claims

        FROM claims

        GROUP BY insurance_company

        ORDER BY claims DESC

    """, conn)

    conn.close()

    return df


def corporate_summary():

    conn = get_connection()

    df = pd.read_sql("""

        SELECT

            corporate,

            COUNT(*) AS claims

        FROM claims

        GROUP BY corporate

        ORDER BY claims DESC

    """, conn)

    conn.close()

    return df