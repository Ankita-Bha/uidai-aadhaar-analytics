import streamlit as st
import pandas as pd
from pathlib import Path

# ======================================================
# Path Resolution (robust for Streamlit execution)
# ======================================================
PROJECT_ROOT = Path(__file__).resolve().parents[2]
TABLES_PATH = PROJECT_ROOT / "outputs" / "tables"
FIGURES_PATH = PROJECT_ROOT / "outputs" / "figures"
SUMMARIES_PATH = PROJECT_ROOT / "outputs" / "summaries"

# ======================================================
# Page Configuration
# ======================================================
st.set_page_config(
    page_title="Aadhaar Operations Health Monitor",
    layout="wide"
)

# ======================================================
# Data Loading (cached, read-only)
# ======================================================
@st.cache_data
def load_tables():
    return {
        "risk": pd.read_csv(TABLES_PATH / "state_risk_summary.csv"),
        "high": pd.read_csv(TABLES_PATH / "high_risk_states.csv"),
        "watch": pd.read_csv(TABLES_PATH / "watchlist_states.csv"),
    }

data = load_tables()

# ======================================================
# Header
# ======================================================
st.title("Aadhaar Operations Health Monitor")
st.caption("Early-Warning & System Health Dashboard (UIDAI Hackathon Project)")

st.markdown("---")

# ======================================================
# KPI Section
# ======================================================
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("🔴 Critical States", len(data["high"]))

with col2:
    st.metric("🟡 Watchlist States", len(data["watch"]))

with col3:
    stable_count = (
        len(data["risk"])
        - len(data["high"])
        - len(data["watch"])
    )
    st.metric("🟢 Stable States", stable_count)

st.markdown("---")

# ======================================================
# System Health Table
# ======================================================
st.subheader("State-Level System Health Overview")

st.dataframe(
    data["risk"],
    use_container_width=True,
    hide_index=True
)

st.markdown("---")

# ======================================================
# Visualisations Section
# ======================================================
st.subheader("Operational Risk Signals")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Enrolment Stress")
    st.image(
        str(FIGURES_PATH / "enrolment_trends_high_stress_states.png"),
        caption="Monthly Aadhaar Enrolment Trends (High-Stress States)",
        width=520
    )

with col2:
    st.markdown("### Demographic Coverage Drift")
    st.image(
        str(FIGURES_PATH / "demographic_coverage_drift_top_states.png"),
        caption="States with Highest Demographic Coverage Drift",
        width=520
    )

st.markdown("### Biometric Load Risk")
st.image(
    str(FIGURES_PATH / "biometric_adult_load_latest_states.png"),
    caption="States with Highest Adult Biometric Load (Latest Month)",
    width=650
)
