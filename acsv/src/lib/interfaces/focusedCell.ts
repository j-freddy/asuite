export enum TableId {
    Accounts = "Accounts",
    ExchangeRates = "Exchange Rates",
    Transactions = "Transactions",
}

export const getCellClass: Record<TableId, string> = {
    [TableId.Accounts]: "account-cell",
    [TableId.ExchangeRates]: "exchange-rate-cell",
    [TableId.Transactions]: "transaction-cell",
};

export interface FocusedCell {
    tableId: TableId;
    row: number;
    col: number;
}
