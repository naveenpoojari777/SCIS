from services.pdf_parser import extract_text, get_all_pdfs
from services.section_extractor import extract_sections

pdf = get_all_pdfs()[0]

text = extract_text(pdf)

sections = extract_sections(text)

for name, content in sections.items():

    print("=" * 60)
    print(name.upper())
    print("=" * 60)
    print(content[:500])
    print()