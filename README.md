<div align="center">

# 🪪 UIDAI Aadhaar Analytics

**An early-warning analytics framework and dashboard that monitors the operational health of India's Aadhaar ecosystem across states.**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)

</div>

---

## 📖 Overview

This project (built for a UIDAI hackathon) analyses large-scale Aadhaar operational data — roughly 5 million rows of enrolment, demographic-update, and biometric-update records pulled from the UIDAI open-data API — to detect states under operational stress. Instead of reactive, volume-based reporting, it builds a proactive **early-warning framework**: each state is scored on enrolment stress, demographic coverage drift, and biometric age-load risk, then classified as **critical**, **watchlist**, or **stable**. The results feed a Streamlit "Aadhaar Operations Health Monitor" dashboard for at-a-glance triage.

## ✨ Features

- Ingests and schema-audits ~5M rows of raw UIDAI API extracts across three dataset families (enrolment, demographic, biometric)
- Consolidates chunked API CSVs into master datasets and applies a dedicated cleaning/standardisation pass
- **Enrolment stress signal** — rolling 6-month mean/std per state and a z-score to flag abnormal enrolment volatility
- **Demographic coverage drift signal** — month-over-month shifts in age-group shares (0–5, 5–17, 18+) per state
- **Biometric age-load signal** — adult biometric-update share vs. a rolling baseline to spot deviation risk
- Cross-dataset synthesis notebook that merges all three signals into a state-level risk table with high / medium / low flags
- Exports reproducible artefacts: risk tables (CSV), trend figures (PNG), and a written synthesis summary
- Streamlit dashboard with KPI cards (critical / watchlist / stable state counts), a state-health table, and risk-signal charts
- Dev-container config for a reproducible Python analysis environment

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Data wrangling | pandas, NumPy |
| Visualisation | Matplotlib |
| Notebooks | Jupyter |
| Dashboard | Streamlit |
| Environment | Dev Container (`python-ml-base` image) |

## 📂 Project Structure

```text
uidai-aadhaar-analytics/
├── .devcontainer/
│   └── devcontainer.json            # Reproducible Python dev environment
├── data/
│   ├── raw/                         # Chunked UIDAI API extracts (enrolment / demographic / biometric) — large CSVs
│   └── processed/                   # Consolidated master + cleaned datasets per category
├── notebooks/
│   ├── 01_schema_and_audit.ipynb    # Schema consistency checks, master-file consolidation
│   ├── 02_data_cleaning.ipynb       # Cleaning & standardisation of all three datasets
│   ├── 03_enrolment_analysis.ipynb  # Enrolment stress z-scores (rolling mean/std)
│   ├── 04_demographic_analysis.ipynb# Age-share coverage-drift computation
│   ├── 05_biometric_analysis.ipynb  # Adult biometric load deviation analysis
│   └── 06_cross_dataset_insights.ipynb # Merges signals into state risk classification
├── outputs/
│   ├── figures/                     # Trend charts (PNG) used by the dashboard
│   ├── tables/                      # Risk tables: state_risk_summary, high_risk_states, watchlist_states, ...
│   └── summaries/final_synthesis_insight.txt
├── docs/
│   └── final_submission.pdf         # Hackathon submission document
├── scripts/
│   └── dashboard/
│       ├── app.py                   # Streamlit "Aadhaar Operations Health Monitor"
│       ├── sections.py
│       └── utils.py
└── requirements.txt
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Jupyter (to run the analysis notebooks)
- ~1 GB of disk space for the bundled datasets

### Installation

```bash
git clone https://github.com/Ankita-Bha/uidai-aadhaar-analytics.git
cd uidai-aadhaar-analytics
pip install streamlit pandas numpy matplotlib jupyter
```

(Alternatively, open the repo in a Dev Container — a `.devcontainer/devcontainer.json` is provided.)

### Usage

Run the notebooks in order (`01` → `06`) to regenerate the processed data and outputs:

```bash
jupyter notebook notebooks/01_schema_and_audit.ipynb
```

Then launch the dashboard (it reads pre-computed tables and figures from `outputs/`):

```bash
streamlit run scripts/dashboard/app.py
```

## 📊 Results

The pipeline produces a state-level risk classification stored in `outputs/tables/`:

- `state_risk_summary.csv` — every state with its enrolment, demographic, and biometric risk flags plus an overall health label
- `high_risk_states.csv` — states classified **critical** (high demographic drift combined with high biometric load), e.g. Chandigarh, Andhra Pradesh, Uttar Pradesh, and West Bengal in the latest run
- `watchlist_states.csv` — states showing elevated demographic drift that warrant monitoring
- Trend figures for enrolment stress, coverage drift, and biometric load in `outputs/figures/`

The synthesis (see `outputs/summaries/final_synthesis_insight.txt`) argues for proactive, targeted intervention rather than reactive volume-based assessment.

## 🔮 Future Improvements

- Normalise state-name variants during cleaning (e.g. "West Bengal" / "Westbengal", "Odisha" / "Orissa") so risk tables aggregate correctly
- Compute risk signals live in the dashboard instead of reading pre-baked CSVs
- Add geographic choropleth maps for state-level risk
- Automate data refresh from the UIDAI open-data API and move large CSVs out of git (e.g. DVC or cloud storage)
- Add configurable thresholds and backtesting for the risk flags

## 👤 Author

**Ankita Bhamidimarri** — [@Ankita-Bha](https://github.com/Ankita-Bha)

---

<div align="center">
<sub>⭐ If you found this project useful, consider giving it a star!</sub>
</div>
