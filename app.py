import streamlit as st
import pandas as pd
from pathlib import Path
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Football Analytics Hub",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Cached data loader
@st.cache_data
def load_data(filename: str) -> pd.DataFrame:
    """Load CSV from data/ folder with date parsing"""
    file_path = Path("data") / filename
    if not file_path.exists():
        st.error(f"File not found: {file_path}")
        return pd.DataFrame()
    
    df = pd.read_csv(file_path)
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    return df

# Load datasets
international_df = load_data("international_matches.csv")
wc_matches_df = load_data("world_cup_matches.csv")
wc_summary_df = load_data("world_cups.csv")
wc_2022_groups = load_data("2022_world_cup_groups.csv")
wc_2022_matches = load_data("2022_world_cup_matches.csv")

st.title("⚽ Football Analytics Hub")
st.markdown("**Explore 150+ years of international football data**")

# Sidebar Filters
st.sidebar.header("🔍 Global Filters")

all_teams = sorted(pd.concat([
    international_df['Home Team'], 
    international_df['Away Team']
]).unique())

selected_teams = st.sidebar.multiselect(
    "Select Teams", 
    options=all_teams,
    default=None
)

if not international_df.empty:
    date_range = st.sidebar.date_input(
        "Date Range",
        value=(international_df['Date'].min().date(), international_df['Date'].max().date()),
        min_value=international_df['Date'].min().date(),
        max_value=international_df['Date'].max().date()
    )

# Main Tabs
tab1, tab2, tab3 = st.tabs(["📊 Dashboard", "📜 Historical Matches", "🏆 World Cups"])

with tab1:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Matches", f"{len(international_df):,}")
    with col2:
        st.metric("World Cups", len(wc_summary_df))
    with col3:
        total_goals = int(international_df['Home Goals'].sum() + international_df['Away Goals'].sum())
        st.metric("Total Goals Scored", f"{total_goals:,}")

    # World Cup Goals Trend
    if not wc_summary_df.empty:
        fig = px.bar(
            wc_summary_df, 
            x="Year", 
            y="Goals Scored", 
            color="Winner",
            title="World Cup Goals Scored by Winner"
        )
        st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.header("International Matches Explorer")
    filtered_df = international_df.copy()
    
    if 'date_range' in locals():
        filtered_df = filtered_df[
            (filtered_df['Date'].dt.date >= date_range[0]) &
            (filtered_df['Date'].dt.date <= date_range[1])
        ]
    
    if selected_teams:
        filtered_df = filtered_df[
            filtered_df['Home Team'].isin(selected_teams) | 
            filtered_df['Away Team'].isin(selected_teams)
        ]
    
    st.dataframe(filtered_df, use_container_width=True, height=700)

with tab3:
    st.header("FIFA World Cup History")
    st.dataframe(wc_summary_df, use_container_width=True)
    
    st.subheader("2022 World Cup Groups")
    st.dataframe(wc_2022_groups, use_container_width=True)

st.caption("Built with Streamlit • Data: Historical Football Records")