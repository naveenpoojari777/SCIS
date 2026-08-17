import streamlit as st
import database.query_manager as qm
from services.ai_investigator import investigate_claim


def show_page():

    st.title("🕵️ AI Investigation Dashboard")
    st.caption("AI-powered Claim Investigation & Fraud Analysis")

    claims = qm.get_all_claims()

    if claims.empty:
        st.warning("No claims found.")
        return

    claim_id = st.selectbox(
        "Select Claim",
        claims["claim_id"].tolist()
    )

    if not st.button("🔍 Generate Investigation"):
        return

    report = investigate_claim(claim_id)

    if report is None:
        st.error("Unable to investigate claim.")
        return

    claim = report["claim"]

    st.divider()

    st.subheader("Claim Summary")

    c1, c2 = st.columns(2)

    with c1:
        st.write("**Patient**:", claim["patient_name"])
        st.write("**Hospital**:", claim["hospital"])
        st.write("**Corporate**:", claim["corporate"])
        st.write("**Diagnosis**:", claim["diagnosis"])

    with c2:
        st.write("**Procedure**:", claim["procedure_name"])
        st.write("**Admission**:", claim["admission_date"])
        st.write("**Enhancement**:", claim["enhancement_amount"])
        st.write("**Room Eligibility**:", claim["room_eligibility"])

    st.divider()

    st.subheader("AI Risk Assessment")

    k1, k2, k3 = st.columns(3)

    k1.metric(
        "Risk Score",
        f'{report["risk_score"]}/100'
    )

    k2.metric(
        "Risk Level",
        report["risk_level"]
    )

    k3.metric(
        "Estimated Leakage",
        f'₹ {report["leakage"]:,.0f}'
    )

    st.progress(report["risk_score"] / 100)

    st.divider()

    st.subheader("Fraud Indicators")

    for item in report["fraud_indicators"]:
        st.success("✓ " + item)

    st.divider()

    st.subheader("Duplicate Billing")

    if report["duplicate_bills"]:
        st.dataframe(report["duplicate_bills"], use_container_width=True)
    else:
        st.info("No duplicate billing detected.")

    st.subheader("Duplicate Medicines")

    if report["duplicate_medicines"]:
        st.dataframe(report["duplicate_medicines"], use_container_width=True)
    else:
        st.info("No duplicate medicines detected.")

    st.subheader("Duplicate Laboratory Tests")

    if report["duplicate_labs"]:
        st.dataframe(report["duplicate_labs"], use_container_width=True)
    else:
        st.info("No duplicate laboratory tests detected.")

    st.divider()

    st.subheader("AI Investigation Narrative")

    st.info(report["narrative"])

    st.divider()

    st.subheader("Recommendations")

    for rec in report["recommendations"]:
        st.write("•", rec)
    