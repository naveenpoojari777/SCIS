import sqlite3
import os
import re

DB_PATH = os.path.join("database", "scis.db")


def get_connection():
    """Return SQLite connection."""
    return sqlite3.connect(DB_PATH)


def load_claims():
    """
    Load all claims from database.
    """

    conn = get_connection()

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM claims
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def load_bill_items():
    """
    Load every billing item.
    """

    conn = get_connection()

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM bill_items
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def normalize_description(text):

    if text is None:
        return ""

    text = text.lower()

    text = re.sub(r"\(duplicate.*?\)", "", text)

    text = re.sub(r"\(repeat.*?\)", "", text)

    text = re.sub(r"\(extra.*?\)", "", text)

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def extract_room_cap(room_text):

    if not room_text:
        return 0

    match = re.search(r"Cap:\s*INR\s*([\d,]+)", room_text)

    if match:

        return float(match.group(1).replace(",", ""))

    return 0


def money(value):

    try:

        return float(str(value).replace(",", ""))

    except:

        return 0