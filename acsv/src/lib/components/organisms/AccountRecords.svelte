<script lang="ts">
    import { getCellClass, TableId } from "$lib/interfaces/focusedCell";
    import type { TableConfig } from "$lib/interfaces/tableConfig";
    import { accountingData } from "$lib/stores/acsv.svelte";
    import { computeReconciliations } from "$lib/utils/accountingComputations";
    import {
        AUTOCOMPLETE_CURRENCIES,
        DEFAULT_CURRENCY,
    } from "$lib/utils/const";
    import {
        focusCell,
        onCellKeyDown,
        updateFocusedCellState,
    } from "$lib/utils/DOMUtils";
    import { buildExchangeRateRecordsFromAccounts } from "$lib/utils/exchangeRateRecords";
    import { createAccountRecord } from "$lib/utils/factories";
    import {
        Button,
        Table,
        TableBody,
        TableBodyCell,
        TableBodyRow,
        TableHead,
        TableHeadCell,
    } from "flowbite-svelte";
    import { tick } from "svelte";
    import type { AccountingData } from "../../interfaces/accountingData";
    import type { AccountRecord } from "../../interfaces/accountRecord";
    import Section from "../atoms/Section.svelte";
    import ExchangeRateRecords from "./ExchangeRateRecords.svelte";

    interface Props {
        className?: string;
    }

    const { className }: Props = $props();

    const tableId = TableId.Accounts;
    const tableCellClass = getCellClass[tableId];

    // Use $derived to reactively get the accounts
    const accountRecords = $derived(accountingData.value.accounts);

    const hasExchangeRateRecords = $derived(
        accountingData.value.accounts.some(
            (account) => account.currency !== DEFAULT_CURRENCY,
        ),
    );

    // Use $derived to reactively compute reconciliations when
    // accountingData.value changes
    const reconciliations = $derived(
        computeReconciliations(accountingData.value),
    );

    const setAccountingData = (data: AccountingData) => {
        accountingData.value = {
            ...data,
            exchangeRates: buildExchangeRateRecordsFromAccounts(
                data.accounts,
                data.exchangeRates,
            ),
        };
    };

    const addAccount = () => {
        setAccountingData({
            ...accountingData.value,
            accounts: [...accountingData.value.accounts, createAccountRecord()],
        });
    };

    const addAccountAndFocus = async () => {
        addAccount();

        // Wait for DOM to update before focusing new cell
        // https://svelte.dev/docs/svelte/lifecycle-hooks#tick
        await tick();

        focusCell(tableCellClass, accountRecords.length - 1, 0);
    };

    const removeAccount = (i: number) => {
        setAccountingData({
            ...accountingData.value,
            accounts: accountingData.value.accounts.filter(
                (_, idx) => idx !== i,
            ),
        });
    };

    const updateAccountField = (
        // Row
        index: number,
        // Column
        field: keyof AccountRecord,
        // Value
        value: string,
    ) => {
        // Iteratively build the new accounts list with the updated field
        const accounts = accountingData.value.accounts.map((account, j) => {
            // Non-target records remain unchanged
            if (j !== index) {
                return account;
            }

            if (field in account) {
                return { ...account, [field]: value };
            }

            throw new Error(`Unknown field: ${field}`);
        });

        setAccountingData({ ...accountingData.value, accounts });
    };

    // Define column configurations for all columns
    const columns: TableConfig<AccountRecord> = [
        {
            descriptor: "Account",
            cellClass: "cell-account",
            width: 48,
            index: 0,
            editable: true,
            field: "account",
            inputClass: "account-input",
        },
        {
            descriptor: "Currency",
            cellClass: "cell-currency",
            width: 1,
            index: 1,
            editable: true,
            field: "currency",
            inputClass: "currency-input",
            datalist: "list-currencies",
        },
        {
            descriptor: "Amount Before",
            cellClass: "cell-amount-before",
            width: 36,
            index: 2,
            editable: true,
            field: "amountBefore",
            inputClass: "amount-before-input",
        },
        {
            descriptor: "Amount After",
            cellClass: "cell-amount-after",
            width: 36,
            index: 3,
            editable: true,
            field: "amountAfter",
            inputClass: "amount-after-input",
        },
        {
            descriptor: "Flow",
            cellClass: "cell-flow",
            width: 24,
            editable: false,
            renderBody: (accountRecord: AccountRecord) =>
                reconciliations
                    .get(accountRecord.account)
                    ?.flowAccount.toFixed(2) ?? "",
        },
        {
            descriptor: "Flow (TS)",
            cellClass: "cell-flow-transactions",
            width: 24,
            editable: false,
            renderBody: (accountRecord: AccountRecord) =>
                reconciliations
                    .get(accountRecord.account)
                    ?.flowTransactionRecords.toFixed(2) ?? "",
        },
        {
            descriptor: "Reconciliation",
            cellClass: "cell-reconciliation",
            width: 1,
            editable: false,
            renderBody: (accountRecord: AccountRecord) =>
                reconciliations
                    .get(accountRecord.account)
                    ?.reconciliation.toFixed(2) ?? "",
        },
    ];
</script>

<Section {className}>
    <Button color="light" class="mb-4" onclick={addAccountAndFocus}>
        Add Account
    </Button>
    <Table
        class="spreadsheet-table accounts-table mb-4"
        onfocusin={(e) => updateFocusedCellState(e, tableId)}
    >
        <colgroup>
            {#each columns as { width }}
                <col class="w-{width}" />
            {/each}
            <!-- Actions column -->
            <col class="w-8" />
        </colgroup>
        <TableHead>
            {#each columns as { descriptor, cellClass }}
                <TableHeadCell class={cellClass}>
                    <p>{descriptor}</p>
                </TableHeadCell>
            {/each}
            <TableHeadCell class="cell-actions">
                <p></p>
            </TableHeadCell>
        </TableHead>
        <TableBody>
            {#each accountRecords as accountRecord, row}
                <TableBodyRow>
                    {#each columns as column}
                        {#if column.editable}
                            <TableBodyCell class={column.cellClass}>
                                <input
                                    type="text"
                                    class={tableCellClass +
                                        " " +
                                        column.inputClass}
                                    id="account-{column.field}-{row}"
                                    data-row={row}
                                    data-col={column.index}
                                    value={accountRecord[column.field]}
                                    list={column.datalist}
                                    oninput={(e) =>
                                        updateAccountField(
                                            row,
                                            column.field,
                                            (e.target as HTMLInputElement)
                                                .value,
                                        )}
                                    onkeydown={(e) =>
                                        onCellKeyDown(
                                            e,
                                            tableCellClass,
                                            row,
                                            column.index,
                                            accountRecords.length,
                                            columns.length,
                                        )}
                                    spellcheck="false"
                                    autocorrect="off"
                                    autocapitalize="off"
                                    autocomplete="off"
                                />
                            </TableBodyCell>
                        {:else}
                            <TableBodyCell
                                class={"cell-not-editable " + column.cellClass}
                            >
                                <p>
                                    {column.renderBody(accountRecord)}
                                </p>
                            </TableBodyCell>
                        {/if}
                    {/each}
                    <TableBodyCell class="cell-actions">
                        <Button
                            color="light"
                            class="delete-row-button"
                            onclick={() => removeAccount(row)}
                        >
                            Remove
                        </Button>
                    </TableBodyCell>
                </TableBodyRow>
            {/each}
        </TableBody>
    </Table>

    {#if hasExchangeRateRecords}
        <ExchangeRateRecords />
    {/if}

    <!-- Datalists for autocomplete -->
    <datalist id="list-currencies">
        {#each AUTOCOMPLETE_CURRENCIES as currency}
            <option value={currency}></option>
        {/each}
    </datalist>
</Section>

<style>
    /* By default it seems the input text is slightly larger than 1em */
    input,
    p {
        font-size: 1em;
    }
</style>
