# AAnalyser - Accounting Analyser

A web app to visualise and analyse accounting data and history in .acsv
files.

<!-- TODO -->

<!-- **Insert preview image here** -->

## Table of Contents

- [Usage Guide](#usage-guide)
    - [Quick Start](#quick-start)
- [Development Guide](#development-guide)
    - [Installation](#installation)
    - [Project Structure](#project-structure)
    - [Static Analysis](#static-analysis)
    - [Testing](#testing)
- [Credits](#credits)

## Usage Guide

### Quick Start

This project uses [uv](https://docs.astral.sh/uv/getting-started/installation/)
as the package manager.

1. Clone this repository.

```sh
git clone git@github.com:j-freddy/aanalyser.git
cd aanalyser
```

2. Create virtual environment with Python 3.12+.

```sh
uv venv --python 3.12
```

3. Activate virtual environment.

```sh
source .venv/bin/activate
```

4. Install dependencies.

```sh
uv sync --no-dev
```

5. Create a copy of `.env.example` and rename it `.env.local`.

If everything has been set up correctly, you can now run the command below.

```sh
streamlit run app.py
```

## Development Guide

Read this section if you want to make changes or contribute to this repository.

### Installation

1. Go through [Quick Start](#quick-start) in the Usage Guide.

2. Install dev dependencies.

```sh
uv sync --dev
```

3. On Visual Studio Code, install the [Ruff
   Extension](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff).
   The settings in `.vscode/` configures Ruff to format and lint your code on
   save.

### Static Analysis

```sh
# Lint
ruff check --fix

# Type check
mypy .

# Format
ruff format
```
