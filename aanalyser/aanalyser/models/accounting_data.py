from typing import Callable, TypeVar

import pandas as pd
from pydantic import BaseModel, Field, field_validator

from aanalyser.factories import empty_accounts_df, empty_transactions_df

T = TypeVar("T")


def _parse_optional_string(
    value: str | None, to_type: Callable[[str], T]
) -> T | None:
    if value is None or value == "":
        return None

    return to_type(value)


def _process_accounts_dataframe(df: pd.DataFrame | None) -> pd.DataFrame:
    if df is None or df.empty:
        # Create empty DataFrame with expected columns
        df = empty_accounts_df()

    df = df.copy()

    # Replace empty strings with None
    df = df.replace("", None)

    # Convert string columns
    for col in ["account", "currency"]:
        if col in df.columns:
            df[col] = df[col].apply(lambda x: _parse_optional_string(x, str))

    # Convert float columns
    for col in ["amount_before", "amount_after"]:
        if col in df.columns:
            df[col] = df[col].apply(lambda x: _parse_optional_string(x, float))

    return df


def _process_transactions_dataframe(df: pd.DataFrame | None) -> pd.DataFrame:
    if df is None or df.empty:
        # Create empty DataFrame with expected columns
        df = empty_transactions_df()

    df = df.copy()

    # Replace empty strings with None
    df = df.replace("", None)

    # Convert day column with validation
    if "day" in df.columns:

        def parse_and_validate_day(value: str | None) -> int | None:
            day = _parse_optional_string(value, int)
            if day is not None and (day < 1 or day > 31):
                raise ValueError(f"Day must be between 1 and 31, got: {day}")
            return day

        df["day"] = df["day"].apply(parse_and_validate_day)

    # Convert string columns
    for col in ["description", "account", "additional_notes"]:
        if col in df.columns:
            df[col] = df[col].apply(
                # Cannot apply str directly, so use lambda s: s
                lambda x: _parse_optional_string(x, lambda s: s)
            )

    # Convert float columns
    for col in ["spend", "spend_corrected"]:
        if col in df.columns:
            df[col] = df[col].apply(lambda x: _parse_optional_string(x, float))

    return df


class AccountingData(BaseModel):
    """
    Accounting data model.

    Available data fields:
    - year: Accounting year.
    - month: Accounting month.

    - accounts: DataFrame of accounts data.
        - accounts["account"]: Account name (str).
        - accounts["currency"]: Account currency (str | None).
        - accounts["amount_before"]: Amount before transactions (float | None).
        - accounts["amount_after"]: Amount after transactions (float | None).

    - transactions: DataFrame of transactions data.
        - transactions["day"]: Day of the month (int | None).
        - transactions["description"]: Transaction description (str | None).
        - transactions["account"]: Associated account (str | None).
        - transactions["spend"]: Spend amount (float | None). This is the spend
          as documented by the bank / financial service. It is used to compute
          the reconciliation and ensure accounting is correct.
        - transactions["spend_corrected"]: Corrected spend amount (float |
          None). This is the adjusted spend taking into consideration the
          context. For example, if I transfer/receive money to/from family, the
          corrected spend would be 0. Similarly, any spend that later gets
          reimbursed (e.g. work expenses) would have a corrected spend of 0.
        - transactions["additional_notes"]: Additional notes (str | None).
    """

    year: int = Field(ge=0)
    month: int = Field(ge=1, le=12)
    accounts: pd.DataFrame
    transactions: pd.DataFrame

    class Config:
        arbitrary_types_allowed = True

    @field_validator("year", mode="before")
    @classmethod
    def parse_year(cls, v: str) -> int:
        return int(v)

    @field_validator("month", mode="before")
    @classmethod
    def parse_month(cls, v: str) -> int:
        return int(v)

    @field_validator("accounts", mode="before")
    @classmethod
    def process_accounts(cls, v: pd.DataFrame) -> pd.DataFrame:
        return _process_accounts_dataframe(v)

    @field_validator("transactions", mode="before")
    @classmethod
    def process_transactions(cls, v: pd.DataFrame) -> pd.DataFrame:
        return _process_transactions_dataframe(v)
