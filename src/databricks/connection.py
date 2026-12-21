"""
Databricks connection utilities.
"""

from databricks.connect import DatabricksSession

from src.config.settings import DATABRICKS_PROFILE


def get_spark_session():
    """
    Create or retrieve a Databricks Spark session.

    Returns:
        SparkSession: Active Databricks Spark session.
    """

    spark = DatabricksSession.builder.serverless().profile(DATABRICKS_PROFILE).getOrCreate()

    return spark