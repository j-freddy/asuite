import pandas as pd

from aanalyser.const import BASE_CURRENCY

_BASE_CURRENCY = BASE_CURRENCY.lower()


def _build_exchange_rate_lookup(
    exchange_rates: pd.DataFrame,
) -> dict[str, float]:
    if not (exchange_rates["base_currency"] == BASE_CURRENCY).all():
        raise ValueError(
            f"Expected all exchange rates to have base currency {BASE_CURRENCY!r}"
        )

    return exchange_rates.set_index("quote_currency")["exchange_rate"].to_dict()


def get_amount_in_base_currency(
    amount: float,
    currency: str,
    exchange_rate_lookup: dict[str, float],
) -> float:
    if currency == BASE_CURRENCY:
        return amount

    return amount / exchange_rate_lookup[currency]


def normalise_accounts_to_base_currency(
    accounts: pd.DataFrame,
    exchange_rate_lookup: dict[str, float],
) -> pd.DataFrame:
    df = accounts.copy()

    for amount_column in ["amount_before", "amount_after"]:
        df[f"{amount_column}_{_BASE_CURRENCY}"] = df.apply(
            lambda row: get_amount_in_base_currency(
                row[amount_column],
                row["currency"],
                exchange_rate_lookup,
            ),
            axis=1,
        )

    return df


def normalise_transactions_to_base_currency(
    transactions: pd.DataFrame,
    accounts: pd.DataFrame,
    exchange_rate_lookup: dict[str, float],
) -> pd.DataFrame:
    if transactions.empty:
        return transactions

    account_currency_lookup = accounts.set_index("account")[
        "currency"
    ].to_dict()

    df = transactions.copy()

    df["currency"] = df.apply(
        lambda row: row.get("currency")
        or account_currency_lookup.get(row["account"], BASE_CURRENCY),
        axis=1,
    )

    df["spend_corrected"] = df["spend_corrected"].fillna(df["spend"])

    df[f"spend_corrected_{_BASE_CURRENCY}"] = df.apply(
        lambda row: get_amount_in_base_currency(
            row["spend_corrected"],
            row["currency"],
            exchange_rate_lookup,
        ),
        axis=1,
    )

    if df[f"spend_corrected_{_BASE_CURRENCY}"].isna().any():
        raise ValueError(
            f"Failed to derive spend_corrected_{_BASE_CURRENCY} for one or more transactions."
        )

    return df


def add_base_currency_to_accounting_data(accounting_data):
    exchange_rate_lookup = _build_exchange_rate_lookup(
        accounting_data.exchange_rates
    )

    accounting_data.accounts = normalise_accounts_to_base_currency(
        accounting_data.accounts,
        exchange_rate_lookup,
    )

    accounting_data.transactions = normalise_transactions_to_base_currency(
        accounting_data.transactions,
        accounting_data.accounts,
        exchange_rate_lookup,
    )
