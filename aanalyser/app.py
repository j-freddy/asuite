import os
from pathlib import Path

import altair as alt
import streamlit as st
from dotenv import load_dotenv

from aanalyser.const import CURRENCY_SYMBOL
from aanalyser.data_transform import (
    get_df_daily_spend,
    get_df_income_spend_savings,
    get_df_spend_by_category,
)
from aanalyser.parser import AccountingData, parse_acsv_from_file
from page import Page

load_dotenv(".env.local")


class MonthView(Page):
    def __init__(self, data_dir: Path) -> None:
        super().__init__(
            title="Month View",
            wide_layout=True,
        )

        self.data_dir = data_dir
        self.chart_height = 400

    def _load_acsv_files(self, data_dir: Path) -> list[Path]:
        return sorted(list(data_dir.glob("*.acsv")))

    def _parse_selected_file(self, file_path: Path) -> AccountingData:
        return parse_acsv_from_file(str(file_path))

    @st.fragment
    def _render_title(self) -> None:
        # TODO Add logo beside title
        st.title("AAnalyser")

    def _render_configurator(self, acsv_files: list[Path]) -> str:
        file_names = [f.name for f in acsv_files]

        selected_file_name = st.selectbox(
            "Select a file to view:",
            file_names,
            index=0,
        )

        return selected_file_name

    @st.fragment
    def _render_metadata(
        self, data: AccountingData, selected_file_name: str
    ) -> None:
        col_year, col_month, col_file = st.columns(3)

        with col_year:
            st.metric("Year", data.year)

        with col_month:
            st.metric("Month", data.month)

        with col_file:
            st.metric("File", selected_file_name)

    @st.fragment
    def _render_dashboard_spend_over_time(
        self,
        data: AccountingData,
        chart_height: int = None,
    ) -> None:
        if chart_height is None:
            chart_height = self.chart_height

        df_daily_spend = get_df_daily_spend(data)

        df_chart = df_daily_spend[
            ["date", "cumulative_spend", "spend_guideline"]
        ]

        # Melt the dataframe for Altair
        df_chart_melted = df_chart.melt(
            id_vars=["date"],
            value_vars=["cumulative_spend", "spend_guideline"],
            var_name="Type",
            value_name="Spend",
        )

        # Rename for display
        df_chart_melted["Type"] = df_chart_melted["Type"].map(
            {
                "cumulative_spend": "Spend",
                "spend_guideline": "Guideline",
            }
        )

        st.subheader("Spend over time")

        # Create Altair line chart
        chart = (
            alt.Chart(df_chart_melted)
            .mark_line(point=True)
            .encode(
                x=alt.X("date:T", title="Date"),
                y=alt.Y("Spend:Q", title=f"Spend ({CURRENCY_SYMBOL})"),
                color=alt.Color("Type:N", legend=alt.Legend(title=None)),
                tooltip=[
                    alt.Tooltip(
                        "date:T",
                        title="Date",
                    ),
                    "Type:N",
                    alt.Tooltip(
                        "Spend:Q",
                        title=f"Spend ({CURRENCY_SYMBOL})",
                        format=",.2f",
                    ),
                ],
            )
            .properties(height=chart_height)
            .interactive()
        )

        st.altair_chart(
            chart
            # Make tooltip hover area larger
            + chart.mark_point(
                size=512, opacity=0, tooltip=alt.TooltipContent("data")
            ),
            use_container_width=True,
        )

        st.dataframe(df_daily_spend, hide_index=True)

    @st.fragment
    def _render_dashboard_spend_by_category(self, data: AccountingData) -> None:
        st.subheader("Spend by category")

        df_spend_by_category = get_df_spend_by_category(data)

        # Calculate percentage
        total = df_spend_by_category["spend"].sum()

        df_spend_by_category["percentage"] = (
            df_spend_by_category["spend"] / total * 100
        )

        # Create Altair horizontal bar chart
        chart = (
            alt.Chart(df_spend_by_category)
            .mark_bar()
            .encode(
                x=alt.X("spend:Q", title=f"Spend ({CURRENCY_SYMBOL})"),
                y=alt.Y("category:N", title="Category", sort="-x"),
                color=alt.Color("category:N", legend=None),
                tooltip=[
                    alt.Tooltip(
                        "category:N",
                        title="Category",
                    ),
                    alt.Tooltip(
                        "spend:Q",
                        title=f"Spend ({CURRENCY_SYMBOL})",
                        format=",.2f",
                    ),
                    alt.Tooltip(
                        "percentage:Q", title="Percentage (%)", format=".1f"
                    ),
                ],
            )
            .properties(height=self.chart_height)
            .interactive()
        )

        st.altair_chart(chart, use_container_width=True)

        st.dataframe(df_spend_by_category, hide_index=True)

    @st.fragment
    def _render_dashboard(self, data: AccountingData) -> None:
        col_spend_over_time, col_spend_by_category = Page.col_split()

        with col_spend_over_time:
            self._render_dashboard_spend_over_time(data)

        with col_spend_by_category:
            self._render_dashboard_spend_by_category(data)

    @st.fragment
    def _render_spend_summary(self, data: AccountingData) -> None:
        df_income_spend_savings = get_df_income_spend_savings(data)

        total_income = df_income_spend_savings["income"].iloc[0]
        total_spend = df_income_spend_savings["spend"].iloc[0]
        savings = df_income_spend_savings["savings"].iloc[0]

        # Display metrics
        col_income, col_spend, col_savings = st.columns(3)

        with col_income:
            st.metric("Income", f"{CURRENCY_SYMBOL}{total_income:,.2f}")

        with col_spend:
            spend_percent = total_spend / total_income * 100

            if total_income == 0:
                st.metric(
                    "Spend",
                    f"{CURRENCY_SYMBOL}{total_spend:,.2f}",
                )
            else:
                st.metric(
                    "Spend",
                    f"{CURRENCY_SYMBOL}{total_spend:,.2f}",
                    delta=f"{spend_percent:.1f}% of Income",
                    delta_color="normal" if spend_percent <= 100 else "inverse",
                    delta_arrow="off",
                )

        with col_savings:
            st.metric("Savings", f"{CURRENCY_SYMBOL}{savings:,.2f}")

    @st.fragment
    def _render_tables(self, data: AccountingData) -> None:
        self._render_accounts(data)

        self._render_transactions(data)

    @st.fragment
    def _render_accounts(self, data: AccountingData) -> None:
        st.subheader("Accounts")

        # Re-order columns
        columns = [
            "account",
            "currency",
            "amount_before",
            "amount_after",
        ]

        st.dataframe(data.accounts[columns], use_container_width=True)

    @st.fragment
    def _render_transactions(self, data: AccountingData) -> None:
        st.subheader("Transactions")

        # Re-order columns
        columns = [
            "day",
            "description",
            "spend",
            "spend_corrected",
            "currency",
            "spend_corrected_gbp",
            "account",
            "additional_notes",
            "category",
            "tags",
        ]

        st.dataframe(
            data.transactions[columns],
            use_container_width=True,
        )

    @st.fragment
    def render_page(self) -> None:
        try:
            # Render title
            self._render_title()

            acsv_files = self._load_acsv_files(self.data_dir)

            if not acsv_files:
                st.warning(f"No .acsv files found in {self.data_dir}")
                st.stop()

            col_configurator, _ = Page.col_split()

            with col_configurator:
                # Render configurator
                selected_file_name = self._render_configurator(acsv_files)

            data = self._parse_selected_file(self.data_dir / selected_file_name)

            col_metadata, col_spend_summary = Page.col_split()

            with col_metadata:
                # Render metadata
                self._render_metadata(data, selected_file_name)

            with col_spend_summary:
                # Render income, spend and savings
                self._render_spend_summary(data)

            # Render dashboard
            self._render_dashboard(data)

            # Render tables
            self._render_tables(data)
        except FileNotFoundError:
            st.error(f"Directory not found: {self.data_dir}")
        except ValueError as e:
            st.error(f"Error parsing file: {str(e)}")
        except Exception as e:
            st.error(f"Unexpected error: {str(e)}")


if __name__ == "__main__":
    data_dir_str = os.getenv("DATA_DIR")

    if not data_dir_str:
        raise ValueError(
            "DATA_DIR environment variable is not set. "
            "Create a .env.local file based on .env.example"
        )

    data_dir = Path(data_dir_str)

    page = MonthView(data_dir)
    page.render()
