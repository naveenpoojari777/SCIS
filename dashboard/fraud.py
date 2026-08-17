import streamlit as st
import pandas as pd

import database.query_manager as qm

from rules.duplicate_billing import detect_duplicate_bills
from rules.duplicate_medicines import detect_duplicate_medicines
from rules.duplicate_lab_tests import detect_duplicate_lab_tests


def show_page():

    st.title("🚨 Fraud Detection")
    st.caption("AI-based Duplicate Billing Analysis")

    # -------------------------------------------------------
    # Load Fraud Data
    # -------------------------------------------------------

    bills = pd.DataFrame(detect_duplicate_bills())
    medicines = pd.DataFrame(detect_duplicate_medicines())
    labs = pd.DataFrame(detect_duplicate_lab_tests())

    # -------------------------------------------------------
    # Summary KPIs
    # -------------------------------------------------------

    st.subheader("Summary")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Duplicate Bills", len(bills))
    c2.metric("Duplicate Medicines", len(medicines))
    c3.metric("Duplicate Lab Tests", len(labs))
    c4.metric(
        "Estimated Leakage",
        f"₹ {qm.get_estimated_leakage():,.0f}"
    )

    st.divider()

    # -------------------------------------------------------
    # Duplicate Bills
    # -------------------------------------------------------

    st.subheader("Duplicate Bills")

    if bills.empty:
        st.success("No duplicate bills detected.")
    else:

        bills = bills.rename(columns={
            "claim_id": "Claim ID",
            "description": "Description",
            "count": "Duplicate Count",
            "leakage": "Leakage (₹)"
        })

        st.dataframe(
            bills,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # -------------------------------------------------------
    # Duplicate Medicines
    # -------------------------------------------------------

    st.subheader("Duplicate Medicines")

    if medicines.empty:
        st.success("No duplicate medicines detected.")
    else:

        medicines = medicines.rename(columns={
            "claim_id": "Claim ID",
            "medicine": "Medicine",
            "count": "Duplicate Count",
            "leakage": "Leakage (₹)"
        })

        st.dataframe(
            medicines,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # -------------------------------------------------------
    # Duplicate Lab Tests
    # -------------------------------------------------------

    st.subheader("Duplicate Lab Tests")

    if labs.empty:
        st.success("No duplicate lab tests detected.")
    else:

        labs = labs.rename(columns={
            "claim_id": "Claim ID",
            "test": "Lab Test",
            "count": "Duplicate Count",
            "leakage": "Leakage (₹)"
        })

        st.dataframe(
            labs,
            use_container_width=True,
            hide_index=True
        )