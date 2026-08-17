from collections import defaultdict

from services.rule_utils import load_bill_items, normalize_description


def detect_duplicate_bills():

    rows = load_bill_items()

    grouped = defaultdict(list)

    for row in rows:

        claim_id = row["claim_id"]

        description = normalize_description(row["description"])

        qty = float(row["quantity"] or 0)

        rate = float(row["unit_rate"] or 0)

        amount = float(row["amount"] or 0)

        key = (
            claim_id,
            description,
            qty,
            rate
        )

        grouped[key].append(amount)

    duplicates = []

    for key, values in grouped.items():

        if len(values) > 1:

            duplicates.append({

                "claim_id": key[0],

                "description": key[1],

                "count": len(values),

                "leakage": sum(values[1:])

            })

    return duplicates


if __name__ == "__main__":

    results = detect_duplicate_bills()

    print("\n" + "=" * 70)
    print("Duplicate Bills")
    print("=" * 70)

    total = 0

    for item in results:

        total += item["leakage"]

        print(item)

    print("\n" + "=" * 70)
    print("Total Leakage : ₹", total)
    print("=" * 70)