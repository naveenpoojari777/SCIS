import pandas as pd
import streamlit as st

st.subheader("⏳ Delayed Claims")

data = pd.DataFrame({
    "Claim ID": ["MA250001", "MA250002", "MA250003"],
    "Hospital": ["Apollo", "Yashoda", "KIMS"],
    "Days Pending": [7, 5, 8],
    "Status": ["Pending", "Pending", "Pending"]
})

st.dataframe(data, use_container_width=True)