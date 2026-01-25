from pydantic import BaseModel, Field, RootModel


class TransactionMetadata(BaseModel):
    category: str = Field(..., alias="Category")
    tags: list[str] | None = Field(default_factory=list, alias="Tags")

    class Config:
        populate_by_name = True


class TransactionMetadataMapping(RootModel):
    root: dict[str, TransactionMetadata] = Field(...)

    def get(
        self,
        key: str,
        default: TransactionMetadata | None = None,
    ) -> TransactionMetadata:
        if default is None:
            default = TransactionMetadata(category="Other", tags=None)

        return self.root.get(key, default)

    def __getitem__(self, key: str) -> TransactionMetadata:
        return self.get(key)

    def __contains__(self, key: str) -> bool:
        return key in self.root

    def items(self):
        return self.root.items()

    def keys(self):
        return self.root.keys()

    def values(self):
        return self.root.values()
