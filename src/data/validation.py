def validate_transaction_columns(df):
    """
    Controleer of een transactiedataset de vereiste kolommen bevat.
    """

    required_columns = {
        "transaction_id",
        "transaction_timestamp",
        "customer_id",
        "amount_eur",
        "direction"
    }

    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    return True


def validate_transaction_values(df):
    """
    Controleer eenvoudige kwaliteitsregels voor transacties.
    """

    if df["transaction_id"].isna().any():
        raise ValueError("transaction_id contains null values")

    if df["amount_eur"].isna().any():
        raise ValueError("amount_eur contains null values")

    if (df["amount_eur"] < 0).any():
        raise ValueError("Negative transaction amounts detected")

    allowed_directions = {"incoming", "outgoing"}

    invalid_directions = (
        set(df["direction"].dropna().unique()) - allowed_directions
    )

    if invalid_directions:
        raise ValueError(
            f"Invalid transaction directions: {invalid_directions}"
        )

    return True