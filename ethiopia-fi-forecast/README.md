# Ethiopia Financial Inclusion Forecasting System

This project forecasts Ethiopia’s financial inclusion progress for 2025–2027 using:
- Unified schema data (observations, events, impact links)
- Event impact modeling
- Trend + event-augmented forecasting
- Interactive Streamlit dashboard

## Project Structure
ethiopia-fi-forecast/
├── data/
│   ├── raw/                      # Starter dataset
│   └── processed/                # Cleaned & enriched data
├── notebooks/
│   ├── task1_data_enrichment.ipynb
│   ├── task2_eda.ipynb
│   ├── task3_event_modeling.ipynb
│   ├── task4_forecasting.ipynb
├── models/
├── dashboard/
│   └── app.py
├── reports/
│   └── figures/
├── requirements.txt
└── README.md

## How to Run
1. Install dependencies:
pip install -r requirements.txt

Code

2. Run the dashboard:
streamlit run dashboard/app.py

Code

## Tasks
### Task 1 — Data Enrichment
- Load unified dataset
- Add new observations, events, impact links
- Document additions in `data_enrichment_log.md`

### Task 2 — Exploratory Data Analysis
- Trends for Access & Usage
- Event timeline
- Correlation analysis
- Key insights

### Task 3 — Event Impact Modeling
- Build event-indicator matrix
- Estimate event effects
- Validate against historical data

### Task 4 — Forecasting
- Trend model
- Event-augmented model
- Scenarios (optimistic/base/pessimistic)

### Task 5 — Dashboard
- Streamlit dashboard with:
- Trends
- Events
- Forecasts
- Scenario selector

