import streamlit as st
import pandas as pd
import plotly.express as px
from typing import Dict

st.set_page_config(
    page_title="WC History Analytics",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dark Mode Toggle
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

# ====================== DATA LOADING ======================
@st.cache_data(ttl=3600)
def load_all_data() -> Dict[str, pd.DataFrame]:
    path = "World+Cup"
    try:
        return {
            "world_cups": pd.read_csv(f"{path}/world_cups.csv"),
            "world_cup_matches": pd.read_csv(f"{path}/world_cup_matches.csv"),
            "international_matches": pd.read_csv(f"{path}/international_matches.csv"),
            "wc_groups_2022": pd.read_csv(f"{path}/2022_world_cup_groups.csv"),
            "data_dict": pd.read_csv(f"{path}/data_dictionary.csv"),
        }
    except Exception as e:
        st.error(f"❌ Data loading error: {e}")
        return {}

data = load_all_data()

# ====================== SIDEBAR ======================
st.sidebar.title("⚽ WC History")
st.sidebar.markdown("**Professional Analytics**")

# Dark Mode Toggle
dark_mode = st.sidebar.toggle("🌙 Dark Mode", value=st.session_state.dark_mode)
st.session_state.dark_mode = dark_mode

page = st.sidebar.radio(
    "Navigation",
    ["🏠 Home", "📊 Historical Data", "⚔️ Head to Head", "📈 Analytics Dashboard", "🌍 2022 World Cup", "📖 Data Dictionary"]
)

# ====================== HOME ======================
if page == "🏠 Home":
    st.title("⚽ World Cup History Analytics Hub")
    st.markdown("### Complete Football Data Platform (1872 - 2022)")
    
    if data:
        col1, col2, col3, col4 = st.columns(4)
        with col1: st.metric("World Cups", len(data["world_cups"]))
        with col2: st.metric("WC Matches", len(data["world_cup_matches"]))
        with col3: st.metric("Intl Matches", f"{len(data['international_matches']):,}")
        with col4: 
            total_goals = data["world_cup_matches"]["Home Goals"].sum() + data["world_cup_matches"]["Away Goals"].sum()
            st.metric("Total Goals", f"{int(total_goals):,}")
        
        st.success("✅ All datasets loaded successfully!")

# ====================== HISTORICAL DATA ======================
elif page == "📊 Historical Data":
    st.title("🏟️ Historical Data Explorer")
    
    tab1, tab2, tab3, tab4 = st.tabs(["World Cups", "WC Matches", "International", "📊 Visualizations"])
    
    with tab1:
        st.dataframe(data["world_cups"], use_container_width=True, hide_index=True)
        st.download_button("📥 Export World Cups CSV", data["world_cups"].to_csv(index=False), "world_cups.csv")
    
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
        st.download_button("📥 Export Filtered Matches", filtered.to_csv(index=False), "matches.csv")
    
    with tab4:
        col1, col2 = st.columns(2)
        with col1:
            fig1 = px.bar(data["world_cups"], x="Year", y="Goals Scored", title="Goals per World Cup")
            st.plotly_chart(fig1, use_container_width=True)
        with col2:
            fig2 = px.line(data["world_cups"], x="Year", y="Matches Played", title="Matches per Tournament")
            st.plotly_chart(fig2, use_container_width=True)

# ====================== HEAD TO HEAD ======================
elif page == "⚔️ Head to Head":
    st.title("⚔️ Head to Head Analysis")
    df = data["world_cup_matches"].copy()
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
            
            c1, c2, c3 = st.columns(3)
            c1.metric(f"{team1} Wins", wins1)
            c2.metric("Draws", draws)
            c3.metric(f"{team2} Wins", wins2)

# ====================== ANALYTICS DASHBOARD ======================
elif page == "📈 Analytics Dashboard":
    st.title("📈 Advanced Analytics Dashboard")
    
    df_wc = data["world_cup_matches"].copy()
    
    st.subheader("Top 10 Goal Scoring Nations")
    home_goals = df_wc.groupby("Home Team")["Home Goals"].sum()
    away_goals = df_wc.groupby("Away Team")["Away Goals"].sum()
    total_goals = (home_goals + away_goals).sort_values(ascending=False).head(10)
    
    fig = px.bar(total_goals, title="Top 10 All-Time Goal Scorers", color=total_goals.values)
    st.plotly_chart(fig, use_container_width=True)

# ====================== 2022 WORLD CUP ======================
elif page == "🌍 2022 World Cup":
    st.title("🌍 2022 FIFA World Cup")
    st.dataframe(data["wc_groups_2022"], use_container_width=True, hide_index=True)

# ====================== DATA DICTIONARY ======================
elif page == "📖 Data Dictionary":
    st.title("📖 Data Dictionary")
    st.dataframe(data["data_dict"], use_container_width=True, hide_index=True)

# Footer
st.caption("⚽ WC History Analytics • Professional Edition with Dark Mode & Export")