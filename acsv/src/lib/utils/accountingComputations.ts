import type { AccountReconciliation } from "$lib/interfaces/accountReconciliation";
import type { AccountingData } from "$lib/interfaces/accountingData";
import type { AccountRecord } from "$lib/interfaces/accountRecord";
import type { TransactionRecord } from "$lib/interfaces/transactionRecord";

export function computeReconciliation(
    account: AccountRecord,
    transactions: TransactionRecord[],
): AccountReconciliation {
    const amountBefore = parseFloat(account.amountBefore);
    const amountAfter = parseFloat(account.amountAfter);
    
    const flowAccount = amountAfter - amountBefore;
    
    // For reconciliation, always use spend (never spendCorrected)
    const flowTransactionRecords = transactions
        .filter(t => t.account === account.account)
        .reduce((sum, t) => {
            // If the spend is not present, treat it as 0 (this means invalid
            // values remain as NaN, except for empty strings)
            const spend = t.spend === "" ? 0 : parseFloat(t.spend);
            return sum - spend;
        }, 0);

    const reconciliation = flowAccount - flowTransactionRecords;

    return {
        flowAccount: flowAccount,
        flowTransactionRecords: flowTransactionRecords,
        reconciliation: reconciliation
    };
}

export function computeReconciliations(data: AccountingData): Map<string, AccountReconciliation> {
    const reconciliations = new Map<string, AccountReconciliation>();

    for (const account of data.accounts) {
        reconciliations.set(account.account, computeReconciliation(account, data.transactions));
    }

    return reconciliations;
}
