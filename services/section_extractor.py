def extract_sections(text):
    """
    Split the PDF text into logical sections.
    """

    sections = {}

    markers = {
        "policy": "CORPORATE HEALTH INSURANCE POLICY",
        "preauth": "CASHLESS PRE-AUTHORIZATION REQUEST FORM",
        "enhancement": "ENHANCEMENT REQUEST LOG",
        "billing": "FINAL ITEMIZATION HOSPITAL LEDGER BILLING REPORT",
        "clinical": "CLINICAL DISCHARGE SUMMARY",
        "progress": "DAILY PROGRESS & NURSING OBSERVATION FLOW LOG",
        "consent": "Informed Legal Consents Obtained"
    }

    for key, marker in markers.items():

        start = text.find(marker)

        if start == -1:
            sections[key] = ""
            continue

        end = len(text)

        for next_marker in markers.values():

            if next_marker == marker:
                continue

            pos = text.find(next_marker, start + 1)

            if pos != -1 and pos < end:
                end = pos

        sections[key] = text[start:end]

    return sections