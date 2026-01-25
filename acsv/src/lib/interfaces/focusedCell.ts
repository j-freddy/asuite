export enum TableId {
    Accounts = "Accounts",
    Transactions = "Transactions",
}

export const getCellClass: Record<TableId, string> = {
    [TableId.Accounts]: "account-cell",
    [TableId.Transactions]: "transaction-cell",
};

export interface FocusedCell {
    tableId: TableId;
    row: number;
    col: number;
}
