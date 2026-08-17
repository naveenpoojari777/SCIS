from services.pdf_parser import extract_text, get_all_pdfs
from services.section_extractor import extract_sections
from services.billing_extractor import extract_bill_items

pdf = get_all_pdfs()[0]

text = extract_text(pdf)

sections = extract_sections(text)

items = extract_bill_items(sections["billing"])

print()

print("=" * 80)

print("TOTAL ITEMS :", len(items))

print("=" * 80)

for item in items:

    print(item)