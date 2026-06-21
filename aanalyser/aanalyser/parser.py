from io import StringIO

import pandas as pd

from aanalyser.const import TRANSACTION_METADATA_MAPPING
from aanalyser.currency_conversion import (
    add_base_currency_to_accounting_data,
)
from aanalyser.models.accounting_data import AccountingData


def parse_acsv_from_file(
    file_path: str,
    extend_transactions: bool = True,
) -> AccountingData:
    """
    Parse an .acsv file into an AccountingData object.

    Args:
        file_path (str): Path to the .acsv file.
        extend_transactions (bool): If True, adds Category and Tags columns.
            Default: True.

    Returns:
        accounting_data (AccountingData): Parsed accounting data object.

    Raises:
        ValueError: If parsing fails due to misformatted content in the file.
    """

    with open(file_path, "r", encoding="utf-8") as f:
        contents = f.read()

    accounting_data = _parse_acsv(contents)
    add_base_currency_to_accounting_data(accounting_data)

    if extend_transactions:
        transactions_with_metadata = _add_metadata_to_transactions(
            accounting_data.transactions
        )
        accounting_data.transactions = transactions_with_metadata

    return accounting_data


def _parse_acsv(contents: str) -> AccountingData:
    """
    Parse .acsv contents from a string.

    Args:
        contents (str): Contains .acsv formatted data.

    Returns:
        accounting_data (AccountingData): Parsed accounting data object.

    Raises:
        ValueError: If parsing fails due to misformatted content.
    """

    # Split into sections
    sections = contents.split("#")

    year: str | None = None
    month: str | None = None
    df_accounts: pd.DataFrame | None = None
    df_exchange_rates: pd.DataFrame | None = None
    df_transactions: pd.DataFrame | None = None

    for section in sections:
        section = section.strip()

        if not section:
            continue

        lines = section.split("\n", 1)

        section_id = lines[0].strip()
        section_content = lines[1].strip() if len(lines) > 1 else ""

        if section_id == "Info":
            # Parse Info section

            for line in section_content.split("\n"):
                line = line.strip()

                if not line or ":" not in line:
                    continue

                key, value = line.split(":", 1)

                key = key.strip()
                value = value.strip()

                if key == "year":
                    year = value
                elif key == "month":
                    month = value

        elif section_id == "Accounts" and section_content:
            # Parse Accounts CSV section
            df_accounts = pd.read_csv(StringIO(section_content), dtype=str)
        elif section_id == "Exchange Rates" and section_content:
            # Parse Exchange Rates CSV section
            df_exchange_rates = pd.read_csv(
                StringIO(section_content), dtype=str
            )

        elif section_id == "Transactions" and section_content:
            # Parse Transactions CSV section
            df_transactions = pd.read_csv(StringIO(section_content), dtype=str)

    # AccountingData takes care of validation and conversions
    return AccountingData(
        year=year,
        month=month,
        accounts=df_accounts,
        exchange_rates=df_exchange_rates,
        transactions=df_transactions,
    )


def _add_metadata_to_transactions(
    transactions_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Add Category and Tags columns to the transactions DataFrame based on
    Description.

    Args:
        transactions_df (pd.DataFrame): The transactions DataFrame.

    Returns:
        pd.DataFrame: A new DataFrame with added Category and Tags columns.
    """

    df = transactions_df.copy()

    df["category"] = df["description"].map(
        lambda desc: TRANSACTION_METADATA_MAPPING[desc].category
    )

    df["tags"] = df["description"].map(
        lambda desc: ", ".join(TRANSACTION_METADATA_MAPPING[desc].tags)
        if TRANSACTION_METADATA_MAPPING[desc].tags
        else None
    )

    # Reorder columns: insert category after description, tags at the end

    original_columns = list(transactions_df.columns)
    desc_index = original_columns.index("description")

    new_columns = (
        original_columns[: desc_index + 1]
        + ["category"]
        + original_columns[desc_index + 1 : -1]
        + ["tags"]
        + [original_columns[-1]]
    )

    df = df[new_columns]

    return df
