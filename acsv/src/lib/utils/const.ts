import transactionDescriptions from '../../../../transactionMetadataMapping.json';

export const ICON_SIZE = 20;

export const DEFAULT_CURRENCY = "GBP";

export const AUTOCOMPLETE_CURRENCIES = [
    "GBP", // British Pound
    "EUR", // Euro
    "USD", // US Dollar
    "CNY", // Chinese Yuan
    "JPY", // Japanese Yen
    "HKD", // Hong Kong Dollar
    "CAD", // Canadian Dollar
];

export const AUTOCOMPLETE_DESCRIPTIONS = Object.keys(transactionDescriptions);

export const TRANSACTION_METADATA = transactionDescriptions;
