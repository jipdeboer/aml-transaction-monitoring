# Transaction Monitoring & AML Analytics

## Project Overview

This project demonstrates an end-to-end data science
workflow for synthetic financial transaction monitoring.

The objective is to explore how data engineering,
feature engineering and machine learning can support
the identification and prioritization of potentially
unusual transaction patterns.

All data used in this project is synthetic.
This project is independent and is not affiliated
with or representative of bank in question internal systems.

## Business Problem

Financial institutions process large volumes of
transactions. Monitoring systems need to identify
unusual patterns while keeping false positives and
investigation workloads manageable.

This project explores:
- Transaction pattern detection
- Structuring and rapid movement scenarios
- Customer-level behavioral features
- Supervised classification
- Unsupervised anomaly detection
- Alert prioritization
- Model evaluation and monitoring

## Technology Stack

- Python
- PySpark
- Databricks
- Delta Lake
- SQL
- Scikit-learn
- MLflow
- Git and GitHub

## Data Architecture

The project follows a Medallion Architecture:

- Bronze: raw ingested transaction data
- Silver: cleaned and validated data
- Gold: analytical features and alert outputs

## Machine Learning

Supervised models:
- Logistic Regression
- Random Forest

Unsupervised approach:
- K-Means clustering-based anomaly detection

Evaluation:
- ROC-AUC
- PR-AUC
- Precision
- Recall
- F1-score
- False-positive analysis
- Threshold analysis

## Alert Prioritization

Model scores are translated into a prioritized
alert queue with supporting behavioral signals.

The output is designed as a demonstration of how
analytical results could support human investigation.

## Important Limitations

- All transaction and customer data is synthetic.
- Synthetic labels are not real AML investigation outcomes.
- Model performance does not demonstrate real-world
  financial crime detection effectiveness.
- Alert priorities and thresholds are illustrative.
- The system does not make automated compliance decisions.

## Repository Structure

See the `notebooks/`, `src/`, `tests/`, `docs/`
and `reports/` directories.

## Future Improvements

- SHAP-based model explainability
- Model calibration
- Advanced anomaly detection (NN)
- Automated data drift monitoring
- MLflow model registry
- Reproducible production pipelines
- Alert feedback and investigation outcomes