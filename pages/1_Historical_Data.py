import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🏟️ Historical Data Explorer")

@st.cache_data
def load_data():
    path = "World+Cup"
    return {
        "world_cups": pd.read_csv(f"{path}/world_cups.csv"),
        "world_cup_matches": pd.read_csv(f"{path}/world_cup_matches.csv"),
        "international_matches": pd.read_csv(f"{path}/international_matches.csv"),
    }

data = load_data()

tab1, tab2, tab3, tab4 = st.tabs(["World Cups", "WC Matches", "International Matches", "📊 Visualizations"])

with tab1:
    st.dataframe(data["world_cups"], use_container_width=True, hide_index=True)

with tab2:
    df = data["world_cup_matches"].copy()
    col1, col2, col3 = st.columns(3)
    year = col1.selectbox("Year", sorted(df["Year"].unique()), index=len(df["Year"].unique())-1)
    stage = col2.selectbox("Stage", ["All"] + sorted(df["Stage"].dropna().unique()))
    team = col3.selectbox("Team", ["All"] + sorted(set(df["Home Team"]) | set(df["Away Team"])))
    
    filtered = df[df["Year"] == year]
    if stage != "All": filtered = filtered[filtered["Stage"] == stage]
    if team != "All":
        filtered = filtered[(filtered["Home Team"] == team) | (filtered["Away Team"] == team)]
    st.dataframe(filtered, use_container_width=True, hide_index=True)

with tab4:
    st.subheader("Goals Scored per World Cup")
    fig = px.bar(data["world_cups"], x="Year", y="Goals Scored", title="Total Goals per Tournament", color="Goals Scored")
    st.plotly_chart(fig, use_container_width=True)
