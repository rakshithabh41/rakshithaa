import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("🔐 Cyber Threat Dashboard – Hacker News")

# -------------------------------
# SAMPLE DATA
# -------------------------------
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
threats = [10, 25, 35, 40, 70, 100, 150]

df_line = pd.DataFrame({"Day": days, "Threats": threats})

cities = ["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai"]
count = [150, 80, 40, 30, 20]

df_bar = pd.DataFrame({"City": cities, "Threat_Count": count})

# -------------------------------
# LAYOUT: 2 COLUMNS
# -------------------------------
col1, col2 = st.columns([1, 1])

# -------------------------------
# LINE CHART (LEFT TOP)
# -------------------------------
with col1:
    st.subheader("📈 Weekly Threat Trend")
    fig_line = px.line(df_line, x="Day", y="Threats", markers=True)
    fig_line.update_layout(height=300)
    st.plotly_chart(fig_line, use_container_width=True)

# -------------------------------
# MAP (RIGHT TOP)
# -------------------------------
with col2:
    st.subheader("🗺 Mumbai Threat Map")

    map_data = pd.DataFrame({
        "city": ["Mumbai"],
        "lat": [19.0760],
        "lon": [72.8777]
    })

    fig_map = px.scatter_mapbox(
        map_data,
        lat="lat",
        lon="lon",
        zoom=5,
        hover_name="city"
    )

    fig_map.update_layout(
        mapbox_style="open-street-map",
        height=300,
        margin=dict(l=0, r=0, t=0, b=0)
    )

    st.plotly_chart(fig_map, use_container_width=True)

# -------------------------------
# BAR CHART (BOTTOM FULL WIDTH)
# -------------------------------
st.subheader("📊 City Threat Comparison")

fig_bar = px.bar(df_bar, x="City", y="Threat_Count", text="Threat_Count")
fig_bar.update_traces(textposition="outside")
fig_bar.update_layout(height=300)

st.plotly_chart(fig_bar, use_container_width=True)
