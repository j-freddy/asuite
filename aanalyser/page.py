from abc import ABC, abstractmethod

import altair as alt
import streamlit as st


@st.cache_resource
def _load_css() -> str:
    file_paths = []

    css_content = ""

    for file_path in file_paths:
        with open(file_path, "r") as f:
            css_content += f.read()

    return css_content


class Page(ABC):
    def __init__(self, title: str | None = None, wide_layout: bool = False):
        self.title = title
        self.wide_layout = wide_layout

        alt.themes.enable("fivethirtyeight")

    def _configure_page(self) -> None:
        page_title = "AAnalyser"

        if self.title:
            page_title += f" | {self.title}"

        st.set_page_config(
            page_title=page_title,
            page_icon="📊",
            initial_sidebar_state="expanded",
            layout="wide" if self.wide_layout else "centered",
        )

    @abstractmethod
    def render_page(self) -> None:
        """
        Render the page-specific content.
        """

        raise NotImplementedError(
            "Subclasses must implement render_page method."
        )

    def render(self) -> None:
        """
        Render the page.

        This method will be called by the main application to render the page.
        It will render any template-like components, such as the sidebar, as wel
        as the page-specific content.

        The page-specific content is defined in the `render_page` method.
        """

        # Load the external CSS
        css_content = _load_css()
        st.html(f"<style>{css_content}</style>")

        self._configure_page()

        # Render the page-specific content
        self.render_page()

    @staticmethod
    def col_split(
        gap_percent: float = 0.05,
    ) -> tuple[
        st.delta_generator.DeltaGenerator, st.delta_generator.DeltaGenerator
    ]:
        """
        Create a dual-column layout with a specified gap percentage.
        """

        col_width = (1 - gap_percent) / 2
        col_one, _, col_two = st.columns([col_width, gap_percent, col_width])
        return col_one, col_two
