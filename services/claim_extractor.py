import re


def find(pattern, text):

    match = re.search(
        pattern,
        text,
        re.IGNORECASE | re.DOTALL
    )

    if match:
        return " ".join(match.group(1).split())

    return ""


def extract_claim_details(text):

    claim = {}

    # -----------------------------------------
    # Insurance Company
    # -----------------------------------------

    claim["insurance_company"] = find(
        r"Insurer:\s*(.*?)\s*Corporate Name:",
        text
    )

    # -----------------------------------------
    # Corporate
    # -----------------------------------------

    claim["corporate"] = find(
        r"Corporate Name:\s*(.*?)\s*Policy Number:",
        text
    )

    # -----------------------------------------
    # Policy Number
    # -----------------------------------------

    claim["policy_number"] = find(
        r"Policy Number:\s*(.*?)\s*Employee ID:",
        text
    )

    # -----------------------------------------
    # Employee ID
    # -----------------------------------------

    claim["employee_id"] = find(
        r"Employee ID:\s*(.*?)\s*Patient Name:",
        text
    )

    # -----------------------------------------
    # Patient Name
    # -----------------------------------------

    claim["patient_name"] = find(
        r"Patient Name:\s*(.*?)\s*\(",
        text
    )

    # -----------------------------------------
    # Sum Insured
    # -----------------------------------------

    claim["sum_insured"] = find(
        r"Sum Insured:\s*INR\s*([\d,]+)",
        text
    )

    # -----------------------------------------
    # Room Eligibility
    # -----------------------------------------

    claim["room"] = find(
        r"Room Eligibility:\s*(.*?)\s*Co-payment",
        text
    )

    # -----------------------------------------
    # Hospital
    # -----------------------------------------

    claim["hospital"] = find(
        r"Hospital Provider:\s*(.*?)\s*\(",
        text
    )

    # -----------------------------------------
    # Admission Date
    # -----------------------------------------

    claim["admission_date"] = find(
        r"Date of Admission:\s*(.*?)\s*Expected",
        text
    )

    # -----------------------------------------
    # Diagnosis
    # -----------------------------------------

    claim["diagnosis"] = find(
        r"Provisional Diagnosis:\s*(.*?)\s*Procedure:",
        text
    )

    # -----------------------------------------
    # Procedure
    # -----------------------------------------

    claim["procedure"] = find(
        r"Procedure:\s*(.*?)\s*ENHANCEMENT REQUEST LOG",
        text
    )

    # -----------------------------------------
    # Enhancement Amount
    # -----------------------------------------

    claim["enhancement_amount"] = find(
        r"Requested Amt\s*\(INR\).*?INR\s*([\d,]+)",
        text
    )

    return claim