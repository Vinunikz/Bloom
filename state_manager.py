import streamlit as st
import pandas as pd

def init_state():
    """Initialize session_state with default empty DataFrames if not set"""
    if "batches" not in st.session_state:
        st.session_state.batches = pd.DataFrame(columns=[
            "batch_id", "variety", "status", "packaging_material"
        ])

    if "harvests" not in st.session_state:
        st.session_state.harvests = pd.DataFrame(columns=[
            "batch_id", "timestamp", "harvest_kg"
        ])

    if "transfers" not in st.session_state:
        st.session_state.transfers = pd.DataFrame(columns=[
            "from", "to", "batch_id", "timestamp"
        ])

    if "env" not in st.session_state:
        st.session_state.env = pd.DataFrame(columns=[
            "batch_id", "timestamp", "temperature_c", "humidity_pct"
        ])

    if "employers" not in st.session_state:
        st.session_state.employers = pd.DataFrame(columns=[
            "employer_id", "name", "role"
        ])

    if "pm_stock" not in st.session_state:
        st.session_state.pm_stock = pd.DataFrame(columns=[
            "material", "quantity"
        ])
