import type { AccountRecord } from "./accountRecord";
import type { TransactionRecord } from "./transactionRecord";

export interface AccountingData {
    year: string;
    month: string;
    accounts: AccountRecord[];
    transactions: TransactionRecord[];
}

// Used when building up the AccountingData object incrementally without
// guarantee that all fields are present
export interface MaybeAccountingData {
    year?: string;
    month?: string;
    accounts: AccountRecord[];
    transactions: TransactionRecord[];
}
