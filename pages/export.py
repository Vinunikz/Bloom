import streamlit as st
import pandas as pd

def show_export(state):
    st.subheader("📤 Export Data")

    data_dict = {
        "Batches": state.batches,
        "Harvests": state.harvests,
        "Transfers": state.transfers,
        "Environment": state.env,
        "Employers": state.employers,
        "Packaging": state.pm_stock
    }

    choice = st.selectbox("Select dataset to export", list(data_dict.keys()))
    df = data_dict[choice]

    st.write(df.head())

    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("Download CSV", csv, f"{choice.lower()}.csv", "text/csv")
