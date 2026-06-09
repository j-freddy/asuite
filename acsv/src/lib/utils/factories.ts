import type { AccountingData } from "$lib/interfaces/accountingData";
import type { AccountRecord } from "$lib/interfaces/accountRecord";
import type { TransactionRecord } from "$lib/interfaces/transactionRecord";
import { DEFAULT_CURRENCY } from "./const";

export const createAccountRecord = (): AccountRecord => ({
    account: "",
    currency: DEFAULT_CURRENCY,
    amountBefore: "",
    amountAfter: "",
});

export const createTransactionRecord = (): TransactionRecord => ({
    day: "",
    description: "",
    spend: "",
    spendCorrected: "",
    account: "",
    additionalNotes: "",
});

export const defaultAccountingData = (): AccountingData => ({
    year: new Date().getFullYear().toString(),
    month: (new Date().getMonth() + 1).toString(),
    accounts: [createAccountRecord()],
    exchangeRates: [],
    transactions: Array.from({ length: 2 }, createTransactionRecord)
});
