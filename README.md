# EDA Chart Studio

An interactive Exploratory Data Analysis (EDA) learning and visualization app inspired by the uploaded **Chart Types – Complete Reference Guide for EDA Students** PDF.

## Features
- Upload your own CSV or use the built-in Iris sample dataset.
- Dataset overview: dimensions, preview, data types, missing values and numeric summary.
- Goal-based chart recommendations.
- Interactive Plotly chart builder with HTML export.
- Searchable reference library containing 44 chart entries across the guide's chart families.
- Practical guidance: what each chart shows, when to use it, when to avoid it and example applications.

## Tech stack
Python, Streamlit, Pandas, Plotly, pytest.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Run tests
```bash
pytest
```

## Project structure
```text
eda-chart-studio/
├── app.py
├── chart_catalog.py
├── requirements.txt
├── README.md
├── .gitignore
└── tests/
    └── test_chart_catalog.py
```

## Notes
The PDF advertises 55+ chart types across 10 categories. This initial application implements a searchable 44-entry reference catalogue based on chart names recoverable from the document text, and an interactive builder for commonly used chart families. Several advanced/specialist charts are documented in the catalogue but are not yet implemented in the builder.

## Source
The reference content and chart-selection guidance are based on the user-provided `Chart.pdf` (51 pages). The application is an educational project, not a replacement for statistical judgment.
