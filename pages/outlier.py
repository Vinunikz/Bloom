import streamlit as st
import plotly.express as px

def show_outlier(env):
    st.subheader("🚨 Outlier Detection (Environment)")

    if env.empty:
        st.info("No environmental data available.")
        return

    q_low = env['temperature_c'].quantile(0.05)
    q_high = env['temperature_c'].quantile(0.95)
    outliers = env[(env['temperature_c'] < q_low) | (env['temperature_c'] > q_high)]

    st.write(f"Detected {len(outliers)} temperature outliers")
    st.dataframe(outliers)

    if not outliers.empty:
        fig = px.scatter(outliers, x='timestamp', y='temperature_c', color='batch_id',
                         title="Temperature Outliers")
        st.plotly_chart(fig, use_container_width=True)
