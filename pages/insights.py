import streamlit as st
import plotly.express as px

def show_insights(batches, harvests, transfers):
    st.subheader("📈 Insights & Analytics")

    if not harvests.empty:
        top_batches = harvests.groupby('batch_id')['harvest_kg'].sum().nlargest(5).reset_index()
        fig = px.bar(top_batches, x='batch_id', y='harvest_kg', title="Top 5 Harvesting Batches")
        st.plotly_chart(fig, use_container_width=True)

    if not transfers.empty:
        flow = transfers.groupby(['from','to']).size().reset_index(name="count")
        fig = px.sunburst(flow, path=['from','to'], values='count', title="Transfer Flow")
        st.plotly_chart(fig, use_container_width=True)

    if not batches.empty:
        status_counts = batches['status'].value_counts().reset_index()
        status_counts.columns = ['status','count']
        fig = px.pie(status_counts, names='status', values='count', title="Batch Status Distribution")
        st.plotly_chart(fig, use_container_width=True)
