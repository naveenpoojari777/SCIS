import streamlit as st
import database.query_manager as qm

def show_page():

    st.title("📋 Claims Explorer")
    st.caption("Search and investigate any claim")

    # ============================================
    # Select Claim
    # ============================================

    claims = qm.get_all_claims()

    claim_list = claims["claim_id"].tolist()

    selected_claim = st.selectbox(
        "Select Claim ID",
        claim_list
    )

    if not selected_claim:
        st.stop()

    # ============================================
    # Claim Details
    # ============================================

    claim = qm.search_claim(selected_claim)

    if claim.empty:
        st.error("Claim not found.")
        st.stop()

    claim = claim.iloc[0]

    st.subheader("Claim Information")

    c1, c2 = st.columns(2)

    with c1:
        st.write("**Claim ID**")
        st.write(claim["claim_id"])

        st.write("**Patient**")
        st.write(claim["patient_name"])

        st.write("**Hospital**")
        st.write(claim["hospital"])

        st.write("**Insurance Company**")
        st.write(claim["insurance_company"])

    with c2:

        st.write("**Corporate**")
        st.write(claim["corporate"])

        st.write("**Diagnosis**")
        st.write(claim["diagnosis"])

        st.write("**Policy Number**")
        st.write(claim["policy_number"])

        st.metric(
            "Claim Amount",
            f"₹ {qm.get_claim_total_amount(selected_claim):,.0f}"
        )

    st.divider()

    # ============================================
    # Bill Items
    # ============================================

    st.subheader("Bill Items")

    bills = qm.get_claim_bill(selected_claim)

    st.dataframe(
        bills,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ============================================
    # Claim Summary
    # ============================================

    st.subheader("Bill Summary")

    total_items = len(bills)

    total_amount = bills["amount"].sum()

    avg_amount = bills["amount"].mean()

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Bill Items",
        total_items
    )

    c2.metric(
        "Average Item Cost",
        f"₹ {avg_amount:,.0f}"
    )

    c3.metric(
        "Total Amount",
        f"₹ {total_amount:,.0f}"
    )