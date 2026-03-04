import streamlit as st
import pages.dashboard as dashboard
import pages.batch as batch
import pages.outlier as outlier
import pages.insights as insights
import pages.export as export
import state_manager

# ✅ Initialize session state
state_manager.init_state()

# Sidebar navigation
st.sidebar.title("🌿 BloomChain Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Batch Explorer", "Outlier Detection", "Insights", "Export Data"])

# Page routing
if page == "Dashboard":
    dashboard.show_dashboard(
        st.session_state.batches,
        st.session_state.harvests,
        st.session_state.transfers,
        st.session_state.env,
        st.session_state.pm_stock
    )

elif page == "Batch Explorer":
    batch.show_batch(
        st.session_state.batches,
        st.session_state.harvests,
        st.session_state.env,
        blockchain=None  # 🔗 pass blockchain if you integrate later
    )

elif page == "Outlier Detection":
    outlier.show_outlier(st.session_state.env)

elif page == "Insights":
    insights.show_insights(
        st.session_state.batches,
        st.session_state.harvests,
        st.session_state.transfers
    )

elif page == "Export Data":
    export.show_export(st.session_state)
