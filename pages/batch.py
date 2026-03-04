import streamlit as st
import plotly.express as px

def show_batch(batches, harvests, env, blockchain):
    st.subheader("🌱 Batch Explorer")

    if batches.empty:
        st.info("No batches available for selected filters.")
        return

    batch_id = st.selectbox("Select Batch", batches['batch_id'].unique())

    selected = batches[batches['batch_id'] == batch_id].iloc[0]
    st.write(f"**Variety:** {selected['variety']} | **Status:** {selected['status']} | **Packaging:** {selected['packaging_material']}")

    st.write("### Harvest Records")
    sub = harvests[harvests['batch_id'] == batch_id]
    st.dataframe(sub)

    if not sub.empty:
        fig = px.bar(sub, x='timestamp', y='harvest_kg', title="Harvest Amounts")
        st.plotly_chart(fig, use_container_width=True)

    st.write("### Environmental Data")
    env_sub = env[env['batch_id'] == batch_id]
    if not env_sub.empty:
        fig = px.scatter(env_sub, x='temperature_c', y='humidity_pct', color='timestamp',
                         title="Environment Scatter")
        st.plotly_chart(fig, use_container_width=True)

    st.write("### Blockchain Records")
    for block in blockchain.chain:
        for tx in block.transactions:
            if tx.get("batch_id") == batch_id:
                st.json(tx)
