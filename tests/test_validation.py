import pandas as pd
import pytest

from src.data.validation import (
    validate_transaction_columns,
    validate_transaction_values
)


def valid_transactions():
    return pd.DataFrame({
        "transaction_id": ["T001", "T002"],
        "transaction_timestamp": [
            "2025-01-01 10:00:00",
            "2025-01-01 11:00:00"
        ],
        "customer_id": ["C001", "C002"],
        "amount_eur": [100.0, 250.0],
        "direction": ["incoming", "outgoing"]
    })


def test_valid_transaction_columns():
    df = valid_transactions()
    assert validate_transaction_columns(df)


def test_valid_transaction_values():
    df = valid_transactions()
    assert validate_transaction_values(df)


def test_negative_amount_raises_error():
    df = valid_transactions()
    df.loc[0, "amount_eur"] = -100

    with pytest.raises(ValueError):
        validate_transaction_values(df)


def test_missing_column_raises_error():
    df = valid_transactions().drop(columns=["customer_id"])

    with pytest.raises(ValueError):
        validate_transaction_columns(df)