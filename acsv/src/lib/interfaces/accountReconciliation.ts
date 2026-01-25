export interface AccountReconciliation {
    // Income computed from the difference in account amounts over time
    flowAccount: number;
    // Income computed from the sum of transaction records
    flowTransactionRecords: number;
    // Difference between the two computed incomes (flowAccount -
    // flowTransactionRecords)
    reconciliation: number;
}
