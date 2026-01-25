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


def empty_transactions_df() -> pd.DataFrame:
    return pd.DataFrame(
        columns=[
            "day",
            "description",
            "spend",
            "spend_corrected",
            "account",
            "additional_notes",
        ]
    )
