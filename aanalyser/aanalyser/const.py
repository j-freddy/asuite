from pydantic_core import from_json

from aanalyser.models.transaction_metadata_mapping import (
    TransactionMetadataMapping,
)

_TRANSACTION_METADATA_MAPPING_PATH = "../transactionMetadataMapping.json"

with open(_TRANSACTION_METADATA_MAPPING_PATH) as f:
    TRANSACTION_METADATA_MAPPING = TransactionMetadataMapping.model_validate(
        from_json(f.read(), allow_partial=True)
    )

BASE_CURRENCY = "GBP"
CURRENCY_SYMBOL = "£"
SPEND_GUIDELINE_PER_DAY = 40

if __name__ == "__main__":
    # Debugging
    print(TRANSACTION_METADATA_MAPPING)
