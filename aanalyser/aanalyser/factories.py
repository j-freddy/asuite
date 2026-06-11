import pandas as pd


def empty_accounts_df() -> pd.DataFrame:
    return pd.DataFrame(
        columns=[
            "account",
            "currency",
            "amount_before",
            "amount_after",
        ]
    )


def empty_exchange_rates_df() -> pd.DataFrame:
    return pd.DataFrame(
        columns=[
            "base_currency",
            "quote_currency",
            "exchange_rate",
        ]
    )


def empty_transactions_df() -> pd.DataFrame:
    return pd.DataFrame(
        columns=[
            "day",
            "description",
            "spend",
            "spend_corrected",
            "currency",
            "spend_corrected_gbp",
            "account",
            "additional_notes",
        ]
    )
