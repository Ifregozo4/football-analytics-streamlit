# ⚽ Football Analytics Hub

A modern, interactive **Streamlit dashboard** for exploring 150+ years of international football matches and FIFA World Cup history.

## ✨ Features

- **Overview Dashboard** — Key metrics, goals, and trends
- **Historical Matches Explorer** — Filter by date, teams, tournaments
- **World Cup Analysis** — Results from 1930–2022 + 2022 groups
- **Team Insights** — Performance tracking
- Interactive Plotly visualizations

## 🛠 Tech Stack

- **Frontend**: Streamlit
- **Data**: Pandas + Plotly
- **Caching**: `@st.cache_data`
- **Python**: 3.11+

## 🚀 Quick Start

```bash
git clone https://github.com/Ifregozo4/football-analytics-streamlit.git
cd football-analytics-streamlit

python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate

pip install -r requirements.txt
streamlit run app.py

eof
