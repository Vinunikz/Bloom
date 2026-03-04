import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# 🌈 Make plots colorful & consistent
def colorful_fig(fig):
    fig.update_layout(
        template="plotly_white",
        title_x=0.5,
        margin=dict(l=10, r=10, t=40, b=10),
        font=dict(size=14),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig

# ⚡ Quick navigation buttons
def quick_actions():
    st.markdown("### ⚡ Quick Actions")
    cols = st.columns(3)
    with cols[0]:
        if st.button("📦 New Batch"):
            st.success("New batch creation workflow goes here...")
    with cols[1]:
        if st.button("🌾 Add Harvest"):
            st.success("Harvest record form goes here...")
    with cols[2]:
        if st.button("🔄 Record Transfer"):
            st.success("Transfer form goes here...")

# 📊 Show top-level metrics
def top_metrics_block(batches, harvests):
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🌱 Total Batches", f"{len(batches)}")

    with col2:
        total_harvest = harvests['harvest_kg'].sum() if not harvests.empty else 0
        st.metric("🌾 Total Harvested (kg)", f"{total_harvest:.1f}")

    with col3:
        active = batches[batches['status'] == "Active"] if not batches.empty else []
        st.metric("✅ Active Batches", f"{len(active)}")

# 🔑 Dashboard insights
def key_metrics_dashboard(batches, harvests, transfers, env, pm_stock):
    st.write("#### 📌 Key Metrics Summary")

    col1, col2 = st.columns(2)

    with col1:
        if not transfers.empty:
            busiest = transfers['to'].value_counts().idxmax()
            st.info(f"🔄 Most transfers go to: **{busiest}**")

        if not pm_stock.empty:
            most_used = pm_stock['material'].value_counts().idxmax()
            st.info(f"📦 Most used packaging: **{most_used}**")

    with col2:
        if not env.empty:
            hottest = env.loc[env['temperature_c'].idxmax()]
            st.warning(f"🌡️ Hottest recorded: {hottest['temperature_c']}°C (Batch {hottest['batch_id']})")

        if not harvests.empty:
            top_batch = harvests.groupby('batch_id')['harvest_kg'].sum().idxmax()
            st.success(f"🌾 Highest yielding batch: **{top_batch}**")
