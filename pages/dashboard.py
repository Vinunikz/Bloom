import streamlit as st
import plotly.express as px
from ui_components import quick_actions, top_metrics_block, key_metrics_dashboard, colorful_fig

def show_dashboard(batches, harvests, transfers, env, pm_stock):
    quick_actions()

    st.subheader("📊 Overview Metrics")
    top_metrics_block(batches, harvests)

    col1, col2 = st.columns([2, 1])

    with col1:
        if not harvests.empty:
            fig = px.line(harvests.groupby('timestamp')['harvest_kg'].sum().reset_index(),
                          x='timestamp', y='harvest_kg', title="🌾 Harvest Over Time")
            st.plotly_chart(colorful_fig(fig), use_container_width=True)
        if not transfers.empty:
            fig = px.histogram(transfers, x='to', title="🔄 Transfers Distribution")
            st.plotly_chart(colorful_fig(fig), use_container_width=True)

    with col2:
        st.metric("🌡️ Avg Temp", f"{env['temperature_c'].mean():.1f} °C" if not env.empty else "N/A")
        st.metric("💧 Avg Humidity", f"{env['humidity_pct'].mean():.1f} %" if not env.empty else "N/A")
        st.metric("📦 Packaging Types", f"{batches['packaging_material'].nunique()}" if not batches.empty else "0")

    st.subheader("🔑 Key Insights")
    key_metrics_dashboard(batches, harvests, transfers, env, pm_stock)
