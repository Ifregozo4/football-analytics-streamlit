import streamlit as st
import pandas as pd

st.title("⚔️ Head to Head Analysis")

@st.cache_data
def load_matches():
    return pd.read_csv("World+Cup/world_cup_matches.csv")

df = load_matches()
teams = sorted(set(df["Home Team"]) | set(df["Away Team"]))

col1, col2 = st.columns(2)
team1 = col1.selectbox("Team 1", teams)
team2 = col2.selectbox("Team 2", teams)

if team1 != team2:
    h2h = df[
        ((df["Home Team"] == team1) & (df["Away Team"] == team2)) |
        ((df["Home Team"] == team2) & (df["Away Team"] == team1))
    ]
    st.dataframe(h2h, use_container_width=True, hide_index=True)
    
    if not h2h.empty:
        wins1 = len(h2h[(h2h["Home Team"] == team1) & (h2h["Home Goals"] > h2h["Away Goals"])])
        wins2 = len(h2h[(h2h["Home Team"] == team2) & (h2h["Home Goals"] > h2h["Away Goals"])])
        draws = len(h2h) - wins1 - wins2
        col1, col2, col3 = st.columns(3)
        col1.metric(f"{team1} Wins", wins1)
        col2.metric("Draws", draws)
        col3.metric(f"{team2} Wins", wins2)
