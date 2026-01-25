import calendar

import pandas as pd

from aanalyser.const import SPEND_GUIDELINE_PER_DAY
from aanalyser.parser import AccountingData


def get_df_income_spend_savings(data: AccountingData) -> pd.DataFrame:
    """
    Generate a summary DataFrame with total income, spend, and savings.

    Columns:
    - income: Total income (float).
    - spend: Total (corrected) spend excluding income (float).
    - savings: Income minus spend (float).
    """

    df_transactions = data.transactions.copy()

    # Use spend_corrected if available, otherwise spend
    df_transactions["amount"] = df_transactions["spend_corrected"].fillna(
        df_transactions["spend"]
    )

    # Get income from transactions with category "Income"
    income_transactions = df_transactions[
        df_transactions["category"] == "Income"
    ]

    total_income: float = income_transactions["amount"].sum()

    # To prevent -0.00 display
    if total_income != 0:
        # Negative as numbers are recorded as spend not income
        total_income = -total_income

    # Get total spend (excluding income category)
    spend_transactions = df_transactions[
        df_transactions["category"] != "Income"
    ]

    total_spend = spend_transactions["amount"].sum()

    savings = total_income - total_spend

    return pd.DataFrame(
        {
            "income": [total_income],
            "spend": [total_spend],
            "savings": [savings],
        }
    )


def get_df_daily_spend(data: AccountingData) -> pd.DataFrame:
    """
    Generate a DataFrame where each row represents a day of the month.

    Columns:
    - date: The date of the day (datetime).
    - day: The day of the month (int).
    - spend: The total (corrected) spend for that day (float).
    - cumulative_spend: The cumulative (corrected) spend up to that day (float).
    - spend_guideline: The spend guideline up to that day (float). This is a
      soft budget cap, not a target spend.
    """

    num_days = calendar.monthrange(data.year, data.month)[1]

    dates = pd.date_range(
        start=f"{data.year}-{data.month:02d}-01",
        periods=num_days,
    )

    df_transactions = data.transactions.copy()

    # Use spend_corrected if available, otherwise spend
    df_transactions["amount"] = df_transactions["spend_corrected"].fillna(
        df_transactions["spend"]
    )

    # Group by day and sum spend
    spend_per_day = df_transactions.groupby("day")["amount"].sum()
    spend_per_day = spend_per_day.reset_index().rename(
        columns={"amount": "spend"}
    )

    # Create daily spend dataframe: date and day skeleton
    df_daily_spend = pd.DataFrame(
        {
            "date": dates,
            # day key is needed as we use day in df_transactions
            # We use it to map to dates
            "day": range(1, num_days + 1),
        }
    )

    # Add daily spend column
    df_daily_spend = df_daily_spend.merge(
        spend_per_day,
        on="day",
        how="left",
    )
    df_daily_spend["spend"] = df_daily_spend["spend"].fillna(0)

    # Add cumulative spend column
    df_daily_spend["cumulative_spend"] = df_daily_spend["spend"].cumsum()

    # Add spending guideline column
    df_daily_spend["spend_guideline"] = (
        df_daily_spend["day"] * SPEND_GUIDELINE_PER_DAY
    )

    return df_daily_spend


def get_df_spend_by_category(data: AccountingData) -> pd.DataFrame:
    """
    Generate a DataFrame that summirises spend by category.

    Columns:
    - category: The (corrected) spend category (string).
    - spend: The total (corrected) spend for that category (float).
    - percentage: The percentage of total (corrected) spend that this category
      represents (float).
    """

    df_transactions = data.transactions.copy()

    # Use spend_corrected if available, otherwise spend
    df_transactions["amount"] = df_transactions["spend_corrected"].fillna(
        df_transactions["spend"]
    )

    # Group by category and sum spend
    df_spend_by_category = (
        df_transactions.groupby("category")["amount"]
        .sum()
        .reset_index()
        .sort_values("amount", ascending=False)
    )

    df_spend_by_category = df_spend_by_category.reset_index(drop=True).rename(
        columns={"amount": "spend"}
    )

    # Calculate percentages
    total_spend = df_spend_by_category["spend"].sum()

    if total_spend > 0:
        df_spend_by_category["percentage"] = (
            df_spend_by_category["spend"] / total_spend * 100
        ).round(1)
    else:
        df_spend_by_category["percentage"] = 0

    return df_spend_by_category
