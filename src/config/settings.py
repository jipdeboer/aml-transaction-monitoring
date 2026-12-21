"""
Central configuration settings for the AML Transaction Monitoring project.
"""

from pathlib import Path


# ============================================================
# 1. PROJECT DIRECTORIES
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"

REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"
MODEL_RESULTS_DIR = REPORTS_DIR / "model_results"


# ============================================================
# 2. DATABRICKS CONFIGURATION
# ============================================================

DATABRICKS_PROFILE = "Jip-Databricks"

CATALOG_NAME = "workspace"
SCHEMA_NAME = "default"

RAW_VOLUME_NAME = "aml_raw"
PROCESSED_VOLUME_NAME = "aml_processed"


# ============================================================
# 3. DATABRICKS STORAGE PATHS
# ============================================================

DATABRICKS_RAW_PATH = f"/Volumes/{CATALOG_NAME}/{SCHEMA_NAME}/{RAW_VOLUME_NAME}"


DATABRICKS_PROCESSED_PATH = f"/Volumes/{CATALOG_NAME}/{SCHEMA_NAME}/{PROCESSED_VOLUME_NAME}"


# ============================================================
# 4. SOURCE DATASET NAMES
# ============================================================

DATASET_NAMES = [
    "transactions",
    "customers",
    "accounts",
    "counterparties"
]


# ============================================================
# 5. SOURCE DATASET PATHS
# ============================================================

DATABRICKS_DATASET_PATHS = {
    dataset_name: f"{DATABRICKS_RAW_PATH}/{dataset_name}.csv"
    for dataset_name in DATASET_NAMES
}