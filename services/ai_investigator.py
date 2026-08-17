import database.query_manager as qm


def investigate_claim(claim_id):

    claim = qm.get_claim(claim_id)

    if claim.empty:
        return None

    claim = claim.iloc[0]

    duplicate_bills = []
    duplicate_medicines = []
    duplicate_labs = []

    leakage = 0

    # ----------------------------
    # Duplicate Bills
    # ----------------------------

    for item in qm.detect_duplicate_bills():

        if item["claim_id"] == claim_id:

            duplicate_bills.append(item)

            leakage += item["leakage"]

    # ----------------------------
    # Duplicate Medicines
    # ----------------------------

    for item in qm.detect_duplicate_medicines():

        if item["claim_id"] == claim_id:

            duplicate_medicines.append(item)

    # ----------------------------
    # Duplicate Labs
    # ----------------------------

    for item in qm.detect_duplicate_lab_tests():

        if item["claim_id"] == claim_id:

            duplicate_labs.append(item)

    # ----------------------------
    # Risk Score
    # ----------------------------

    score = 0

    if duplicate_bills:
        score += 35

    if duplicate_medicines:
        score += 30

    if duplicate_labs:
        score += 25

    enhancement = str(claim["enhancement_amount"]).replace(",", "")

    try:

        if float(enhancement) >= 100000:

            score += 10

    except:

        pass

    score = min(score, 100)

    # ----------------------------
    # Risk Level
    # ----------------------------

    if score >= 80:

        level = "HIGH"

    elif score >= 50:

        level = "MEDIUM"

    else:

        level = "LOW"

    # ----------------------------
    # Confidence
    # ----------------------------

    confidence = min(95 + len(duplicate_bills), 99)

    # ----------------------------
    # Fraud Indicators
    # ----------------------------

    indicators = []

    if duplicate_bills:

        indicators.append("Duplicate Billing")

    if duplicate_medicines:

        indicators.append("Duplicate Medicine")

    if duplicate_labs:

        indicators.append("Duplicate Laboratory Test")

    if score >= 80:

        indicators.append("High Financial Risk")

    # ----------------------------
    # AI Narrative
    # ----------------------------

    narrative = f"""
Claim {claim_id} was analysed using SCIS AI Investigation Engine.

The system identified {len(indicators)} fraud indicator(s).

Estimated financial leakage is ₹{leakage:,.0f}.

Risk Level: {level}

The duplicated billing patterns indicate possible overcharging.

A manual pre-payment audit is recommended before claim settlement.
"""

    # ----------------------------
    # Recommendations
    # ----------------------------

    recommendations = [

        "Verify duplicate medicines",

        "Review duplicate laboratory tests",

        "Cross-check billing ledger",

        "Validate enhancement request",

        "Escalate to Medical Audit Team"
    ]

    return {

        "claim": claim,

        "risk_score": score,

        "risk_level": level,

        "confidence": confidence,

        "leakage": leakage,

        "duplicate_bills": duplicate_bills,

        "duplicate_medicines": duplicate_medicines,

        "duplicate_labs": duplicate_labs,

        "fraud_indicators": indicators,

        "recommendations": recommendations,

        "narrative": narrative

    }