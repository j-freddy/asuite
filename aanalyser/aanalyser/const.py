import os
from pathlib import Path

from dotenv import load_dotenv
from pydantic_core import from_json

from aanalyser.models.transaction_metadata_mapping import (
    TransactionMetadataMapping,
)

_ENV_LOCAL_PATH = Path(".env.local")
_TRANSACTION_METADATA_MAPPING_PATH = "../transactionMetadataMapping.json"

with open(_TRANSACTION_METADATA_MAPPING_PATH) as f:
    TRANSACTION_METADATA_MAPPING = TransactionMetadataMapping.model_validate(
        from_json(f.read(), allow_partial=True)
    )

BASE_CURRENCY = "GBP"
CURRENCY_SYMBOL = "£"


def _get_env_local(key: str) -> str:
    """
    Read a value from .env.local (real environment variables take precedence).
    Raise an error if the file does not exist or the key is not set.
    """

    if not _ENV_LOCAL_PATH.is_file():
        raise FileNotFoundError(
            f"{_ENV_LOCAL_PATH} does not exist. "
            "Create a .env.local file based on .env.example"
        )

    value = os.getenv(key)

    if not value:
        raise ValueError(
            f"{key} is not set in {_ENV_LOCAL_PATH}. "
            "Add it based on .env.example"
        )

    return value


load_dotenv(_ENV_LOCAL_PATH)

DATA_DIR = Path(_get_env_local("DATA_DIR"))
SPEND_GUIDELINE_PER_DAY = int(_get_env_local("SPEND_GUIDELINE_PER_DAY"))
# Day of the month the rent or mortgage is paid
HOUSING_PAYMENT_DAY = int(_get_env_local("HOUSING_PAYMENT_DAY"))
HOUSING_PAYMENT_AMOUNT = int(_get_env_local("HOUSING_PAYMENT_AMOUNT"))

if __name__ == "__main__":
    # Debugging
    print(TRANSACTION_METADATA_MAPPING)
