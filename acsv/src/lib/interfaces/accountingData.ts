import type { AccountRecord } from "./accountRecord";
import type { ExchangeRateRecord } from "./exchangeRateRecord";
import type { TransactionRecord } from "./transactionRecord";

export interface AccountingData {
    year: string;
    month: string;
    accounts: AccountRecord[];
    exchangeRates: ExchangeRateRecord[];
    transactions: TransactionRecord[];
}

// Used when building up the AccountingData object incrementally without
// guarantee that all fields are present
export interface MaybeAccountingData {
    year?: string;
    month?: string;
    accounts: AccountRecord[];
    exchangeRates?: ExchangeRateRecord[];
    transactions: TransactionRecord[];
}
