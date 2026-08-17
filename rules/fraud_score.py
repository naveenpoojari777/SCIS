from rules.duplicate_billing import detect_duplicate_bills
from rules.duplicate_lab_tests import detect_duplicate_lab_tests
from rules.duplicate_medicines import detect_duplicate_medicines


def calculate_fraud_score(claim_id):

    score = 0
    findings = []
    leakage = 0

    # -----------------------------
    # Duplicate Billing
    # -----------------------------
    duplicate_bills = [
        item for item in detect_duplicate_bills()
        if item["claim_id"] == claim_id
    ]

    if duplicate_bills:
        score += 20
        findings.append("Duplicate Billing")

        for item in duplicate_bills:
            leakage += item["leakage"]

    # -----------------------------
    # Duplicate Laboratory Tests
    # -----------------------------
    duplicate_labs = [
        item for item in detect_duplicate_lab_tests()
        if item["claim_id"] == claim_id
    ]

    if duplicate_labs:
        score += 20
        findings.append("Duplicate Laboratory Tests")

        for item in duplicate_labs:
            leakage += item["leakage"]

    # -----------------------------
    # Duplicate Medicines
    # -----------------------------
    duplicate_medicines = [
        item for item in detect_duplicate_medicines()
        if item["claim_id"] == claim_id
    ]

    if duplicate_medicines:
        score += 30
        findings.append("Duplicate Medicines")

        for item in duplicate_medicines:
            leakage += item["leakage"]

    # -----------------------------
    # Risk Level
    # -----------------------------
    if score >= 70:
        risk = "🔴 HIGH"

    elif score >= 40:
        risk = "🟠 MEDIUM"

    else:
        risk = "🟢 LOW"

    return {
        "score": score,
        "risk": risk,
        "findings": findings,
        "leakage": leakage,
    }


if __name__ == "__main__":

    result = calculate_fraud_score("MA260001")

    print("\nFraud Score Result")
    print("=" * 50)
    print(result)