import streamlit as st
import database.query_manager as qm
import os

print("EXECUTIVE FILE:", __file__)
print("WORKING DIRECTORY:", os.getcwd())

def show_page():

    st.title("🏥 Smart Claims Intelligence System")
    st.caption("Executive Dashboard")

    # =====================================================
    # KPI CARDS
    # =====================================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Claims",
        qm.get_total_claims()
    )

    c2.metric(
        "Bill Items",
        qm.get_total_bill_items()
    )

    c3.metric(
        "Claim Amount",
        f"₹ {qm.get_total_amount():,.0f}"
    )

    c4.metric(
        "Estimated Leakage",
        f"₹ {qm.get_estimated_leakage():,.0f}"
    )

    st.divider()

    # =====================================================
    # FRAUD SUMMARY
    # =====================================================

    st.subheader("Fraud Indicators")

    f1, f2, f3 = st.columns(3)

    f1.metric(
        "Duplicate Bills",
        qm.get_duplicate_bill_count()
    )

    f2.metric(
        "Duplicate Medicines",
        qm.get_duplicate_medicine_count()
    )

    f3.metric(
        "Duplicate Lab Tests",
        qm.get_duplicate_lab_count()
    )

    st.divider()

    # =====================================================
    # CATEGORY SUMMARY
    # =====================================================

    st.subheader("Category-wise Claim Amount")

    category = qm.get_category_summary()

    if not category.empty:

        st.bar_chart(
            category.set_index("category")["total_amount"]
        )

        st.dataframe(
            category,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # =====================================================
    # HOSPITAL SUMMARY
    # =====================================================

    st.subheader("Hospital Summary")

    hospital = qm.get_hospital_summary()

    st.dataframe(
        hospital,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =====================================================
    # INSURANCE SUMMARY
    # =====================================================

    st.subheader("Insurance Companies")

    insurance = qm.get_insurance_summary()

    st.dataframe(
        insurance,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =====================================================
    # CORPORATE SUMMARY
    # =====================================================

    st.subheader("Corporate Summary")

    corporate = qm.get_corporate_summary()

    st.dataframe(
        corporate,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =====================================================
    # RECENT CLAIMS
    # =====================================================

    st.subheader("Recent Claims")

    recent = qm.get_recent_claims()

    st.dataframe(
        recent,
        use_container_width=True,
        hide_index=True
    )