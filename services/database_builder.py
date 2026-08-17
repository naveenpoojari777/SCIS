import os

from services.pdf_parser import get_all_pdfs
from services.pdf_parser import extract_text

from services.claim_extractor import extract_claim_details
from services.billing_extractor import extract_bill_items

from database.db_manager import (
    create_database,
    insert_claim,
    insert_bill_item,
    clear_claims,
    clear_bill_items
)


def build_database():

    create_database()

    clear_claims()
    clear_bill_items()

    pdfs = get_all_pdfs()

    print(f"\nFound {len(pdfs)} PDFs\n")

    total_bill_items = 0

    for index, pdf in enumerate(pdfs, start=1):

        print("="*60)
        print(os.path.basename(pdf))

        text = extract_text(pdf)

        claim = extract_claim_details(text)

        claim["claim_id"] = f"MA26{index:04d}"

        claim["pdf_name"] = os.path.basename(pdf)

        insert_claim(claim)

        print("✓ Claim Saved")

        bill_items = extract_bill_items(text)

        for item in bill_items:

            item["claim_id"] = claim["claim_id"]

            insert_bill_item(item)

        total_bill_items += len(bill_items)

        print(f"✓ {len(bill_items)} Bill Items Saved")

    print("\n"+"="*60)

    print("DATABASE BUILD COMPLETE")

    print(f"Claims : {len(pdfs)}")

    print(f"Bill Items : {total_bill_items}")

    print("="*60)


if __name__ == "__main__":

    build_database()