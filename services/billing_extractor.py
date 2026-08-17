import re


def extract_bill_items(billing_text):
    """
    Extract itemized billing rows from the billing section.
    """

    items = []

    lines = billing_text.split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Skip headers
        if line.startswith("FINAL ITEMIZATION"):
            continue

        if line.startswith("* TARGET"):
            continue

        if line.startswith("Date Billing"):
            continue

        # Match lines ending with Qty Rate Amount
        match = re.match(
            r"(\d{2}-[A-Za-z]{3}-\d{4})\s+(.*)\s+(\d+)\s+(\d+)\s+(\d+)$",
            line
        )

        if match:

            date = match.group(1)

            middle = match.group(2)

            qty = float(match.group(3))

            rate = float(match.group(4))

            amount = float(match.group(5))

            words = middle.split()

            # Category = first two words
            if len(words) >= 2:

                category = " ".join(words[:2])

                description = " ".join(words[2:])

            else:

                category = middle

                description = ""

            items.append({

                "date": date,

                "category": category,

                "description": description,

                "qty": qty,

                "rate": rate,

                "amount": amount

            })

    return items