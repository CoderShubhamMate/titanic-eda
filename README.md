# Titanic Survival EDA

![Titanic EDA CI](https://github.com/CoderShubhamMate/titanic-eda/actions/workflows/ci.yml/badge.svg)

## Business Questions & Key Findings
- **Ticket Class Impact**: 1st Class passengers survived at **62.6%** vs **24.2%** in 3rd Class.
- **Demographics**: Average passenger age was **29.3 yrs**; average fare was **\.10**.
- **Data Cleaning**: Dropped \deck\ (77% missing), imputed \ge\ with median, removed 2 rows missing \embarked\.

## Tech Stack
- **Data & Charts**: Python 3.11, Pandas, Matplotlib
- **Quality & CI/CD**: pytest, flake8, GitHub Actions (Artifacts)
