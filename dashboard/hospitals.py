import streamlit as st
import database.query_manager as qm

from rules.duplicate_billing import detect_duplicate_bills
from rules.duplicate_medicines import detect_duplicate_medicines
from rules.duplicate_lab_tests import detect_duplicate_lab_tests


def show_page():

    st.title("🏥 Hospital Analytics")
    st.caption("Hospital performance and billing analytics")

    summary = qm.get_hospital_summary()

    if summary.empty:
        st.warning("No hospital data available.")
        return

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Hospitals", len(summary))
    c2.metric("Claims", int(summary["claims"].sum()))
    c3.metric("Claim Amount", f"₹ {summary['total_amount'].sum():,.0f}")
    c4.metric("Average Claim", f"₹ {summary['average_claim'].mean():,.0f}")

    st.divider()

    st.subheader("Hospital Summary")

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    hospital = st.selectbox(
        "Select Hospital",
        summary["hospital"]
    )

    claims = qm.get_claims_by_hospital(hospital)

    st.subheader("Claims")

    st.dataframe(
        claims,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Top Billing Categories")

    st.dataframe(
        qm.get_top_categories(hospital),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Duplicate Detection")

    dup_bill = len([
        x for x in detect_duplicate_bills()
        if x["claim_id"] in claims["claim_id"].tolist()
    ])

    dup_med = len([
        x for x in detect_duplicate_medicines()
        if x["claim_id"] in claims["claim_id"].tolist()
    ])

    dup_lab = len([
        x for x in detect_duplicate_lab_tests()
        if x["claim_id"] in claims["claim_id"].tolist()
    ])

    a, b, c = st.columns(3)

    a.metric("Duplicate Bills", dup_bill)
    b.metric("Duplicate Medicines", dup_med)
    c.metric("Duplicate Lab Tests", dup_lab)