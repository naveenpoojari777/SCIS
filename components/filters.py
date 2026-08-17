import streamlit as st

def apply_filters(df):

    st.sidebar.header("Filters")

    hospital = st.sidebar.selectbox(
        "Hospital",
        ["All"] + list(df["Hospital"].unique())
    )

    status = st.sidebar.selectbox(
        "Status",
        ["All"] + list(df["Status"].unique())
    )

    corporate = st.sidebar.selectbox(
        "Corporate",
        ["All"] + list(df["Corporate"].unique())
    )

    search = st.sidebar.text_input("Search Claim")

    # APPLY FILTERS
    if hospital != "All":
        df = df[df["Hospital"] == hospital]

    if status != "All":
        df = df[df["Status"] == status]

    if corporate != "All":
        df = df[df["Corporate"] == corporate]

    if search:
        df = df[df["Claim ID"].astype(str).str.contains(search, case=False)]

    return df