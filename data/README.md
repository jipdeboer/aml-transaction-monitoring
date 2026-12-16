# Data Documentation

## 1. Project Overview

This project focuses on developing a synthetic Anti-Money Laundering (AML) transaction monitoring solution.

The dataset is used to explore transaction patterns, identify potentially suspicious behaviour, engineer predictive features and develop machine learning models for transaction monitoring.

**Important:** All data used in this project is synthetic. It does not contain real customer information, real bank transactions or confidential information from bank in question or any other financial institution.

## 2. Dataset Structure

The original dataset consists of four compressed CSV files:

| File | Description |
|---|---|
| `transactions.csv.gz` | Synthetic financial transactions |
| `customers.csv.gz` | Synthetic customer information |
| `accounts.csv.gz` | Synthetic bank account information |
| `counterparties.csv.gz` | Synthetic counterparty information |

### Transactions

Contains transaction-level information, including:

- Transaction ID
- Transaction timestamp
- Account and customer IDs
- Counterparty ID
- Transaction amount in EUR
- Transaction direction (incoming/outgoing)
- Transaction channel
- Counterparty country
- Merchant category
- Device ID
- Weekend indicator
- Synthetic suspicious transaction label
- Synthetic scenario label

### Customers

Contains synthetic customer-level information, including:

- Customer ID
- Customer risk band
- Customer type
- Home country
- Occupation sector

### Accounts

Contains synthetic bank account information linked to customers.

### Counterparties

Contains synthetic information about transaction counterparties, including their type and sector.

## 3. Directory Structure

The data directory follows this structure:

```text
data/
├── raw/
│   ├── transactions.csv.gz
│   ├── customers.csv.gz
│   ├── accounts.csv.gz
│   └── counterparties.csv.gz
│
├── processed/
│   └── (generated datasets)
│
└── README.md
```

- `raw/`: Original, unmodified synthetic input data.
- `processed/`: Locally generated intermediate or processed datasets.
- `README.md`: Documentation describing the data.

## 4. Data Processing

The project uses a Medallion Architecture to structure data processing:

- **Bronze:** Raw data ingested into Delta tables.
- **Silver:** Cleaned and validated transaction data.
- **Gold:** Aggregated features, model-ready datasets and alert prioritisation outputs.

Data processing and feature engineering are performed using Databricks and PySpark.

## 5. Synthetic Labels and Limitations

The dataset includes synthetic labels such as `is_suspicious` and `scenario_label`.

These labels represent simulated suspicious transaction behaviour and are used for model training and evaluation.

They should not be interpreted as confirmed money laundering, actual suspicious activity reports or real-world investigation outcomes.

Label columns must not be used as predictive model input features, as this would introduce target leakage.

## 6. Data Privacy and GitHub

Raw and processed data files are excluded from version control through `.gitignore`.

Only documentation and code should be committed to the public GitHub repository.

The repository should not contain raw datasets, customer-level records or generated transaction data.

## 7. Intended Use

The dataset is used for educational and portfolio purposes, specifically:

- Transaction monitoring and AML analytics
- Data quality validation
- PySpark data engineering
- Feature engineering
- Machine learning classification
- Anomaly detection
- Model evaluation
- Alert prioritisation

The project demonstrates technical concepts and does not represent a production-ready AML detection system.
