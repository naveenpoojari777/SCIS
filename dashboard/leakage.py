import streamlit as st
import database.query_manager as qm


def show_page():

    st.title("💰 Leakage Analytics")
    st.caption("Financial Leakage Monitoring Dashboard")

    st.success("Step 1")

    total = qm.get_total_leakage()

    st.success("Step 2")

    categories = qm.get_leakage_by_category()

    st.success("Step 3")

    top_claims = qm.get_top_leakage_claims()

    st.success("Step 4")

    hospitals = qm.get_leakage_by_hospital()

    st.success("Step 5")

    st.metric("Estimated Leakage", f"₹ {total:,.0f}")

    st.write(categories)

    st.write(top_claims)

    st.write(hospitals)