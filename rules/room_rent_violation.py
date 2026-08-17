import sqlite3
import os
import re

DB_PATH = os.path.join("database", "scis.db")


def extract_room_cap(room_text):

    if not room_text:
        return None

    match = re.search(r"Cap:\s*INR\s*([\d,]+)", room_text)

    if match:
        return float(match.group(1).replace(",", ""))

    return None


def detect_room_rent_violation():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            c.claim_id,
            c.room,
            b.description,
            b.quantity,
            b.unit_rate,
            b.amount
        FROM claims c
        JOIN bill_items b
        ON c.claim_id = b.claim_id
    """)

    rows = cursor.fetchall()

    conn.close()

    violations = []

    for row in rows:

        claim_id = row[0]
        room_policy = row[1]
        description = row[2].lower()

        if "room" not in description:
            continue

        qty = row[3]
        rate = row[4]

        cap = extract_room_cap(room_policy)

        if cap is None:
            continue

        if rate > cap:

            excess = (rate - cap) * qty

            violations.append({

                "claim_id": claim_id,

                "allowed_rate": cap,

                "billed_rate": rate,

                "days": qty,

                "leakage": excess

            })

    return violations


if __name__ == "__main__":

    results = detect_room_rent_violation()

    print("\n" + "=" * 70)
    print("ROOM RENT VIOLATIONS")
    print("=" * 70)

    total = 0

    for item in results:

        total += item["leakage"]
        print(item)

    print("\n" + "=" * 70)
    print("Total Leakage : ₹", total)
    print("=" * 70)