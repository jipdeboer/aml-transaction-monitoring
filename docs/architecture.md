# Transaction Monitoring – Architecture

## 1. Project Overview

This project demonstrates a transaction monitoring pipeline using synthetic transaction data, data engineering, machine learning and anomaly detection.

The objective is to identify potentially suspicious transactions and prioritize alerts based on model scores and supporting signals.

## 2. Data Architecture

The project follows a Medallion Architecture consisting of Bronze, Silver and Gold layers.

```text
Synthetic CSV data
       |
       v
   Bronze layer
       |
       v
   Silver layer
  (cleaned data)
       |
       v
 Feature Engineering
       |
       v
    Gold layer
       |
       +----------------------+
       |                      |
       v                      v
 Supervised ML          Anomaly Detection
       |                      |
       +----------+-----------+
                  |
                  v
           Model Evaluation
                  |
                  v
         Alert Prioritization
                  |
                  v
             Alert Queue
                  |
                  v
          Monitoring & Reports
```

## 3. Data Layers

### Bronze Layer
The Bronze layer stores the original synthetic transaction data with minimal transformations.

### Silver Layer
The Silver layer contains cleaned and validated transaction data. Data quality checks are performed to identify missing transaction IDs, invalid transaction amounts and duplicate transaction IDs.

### Gold Layer
The Gold layer contains prepared transaction data and engineered features used for machine learning and alert prioritization.

All three layers are stored as Delta tables.

## 4. Machine Learning

The project uses two approaches:

- **Supervised Machine Learning:** Logistic Regression and Random Forest use synthetic labels for training and evaluation.
- **Anomaly Detection:** K-Means identifies transactions that differ from typical transaction patterns.

The train/test split is temporal to ensure that the model is evaluated on a later period than the training data.

Synthetic labels are used only for training and evaluation and are not included as model input features.

## 5. Alert Prioritization

Model scores and supporting signals are used to prioritize potentially suspicious transactions.

The alert queue ranks transactions based on a model score and supporting signals, helping identify which transactions should be reviewed first.

## 6. Monitoring and Reporting

Model performance is evaluated using metrics such as ROC-AUC and PR-AUC.

MLflow is used to track experiments, model parameters and evaluation metrics.

## 7. Design Decisions and Limitations

- All transaction data is fully synthetic.
- Bronze, Silver and Gold layers are stored as Delta tables.
- The train/test split is temporal.
- Synthetic labels are only used for training and evaluation, not as model input.
- The alert queue ranks transactions based on a model score and supporting signals.
- This project is a portfolio demonstration and is not a validated AML decision system.
