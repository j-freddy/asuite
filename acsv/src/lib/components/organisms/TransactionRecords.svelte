<script lang="ts">
    import { getCellClass, TableId } from "$lib/interfaces/focusedCell";
    import type { TableConfig } from "$lib/interfaces/tableConfig";
    import { accountingData } from "$lib/stores/acsv.svelte";
    import { AUTOCOMPLETE_DESCRIPTIONS } from "$lib/utils/const";
    import {
        focusCell,
        onCellKeyDown,
        updateFocusedCellState,
    } from "$lib/utils/DOMUtils";
    import { createTransactionRecord } from "$lib/utils/factories";
    import {
        Button,
        ButtonGroup,
        Table,
        TableBody,
        TableBodyCell,
        TableBodyRow,
        TableHead,
        TableHeadCell,
    } from "flowbite-svelte";
    import { tick } from "svelte";
    import type { TransactionRecord } from "../../interfaces/transactionRecord";
    import Section from "../atoms/Section.svelte";

    interface Props {
        className?: string;
    }

    const { className }: Props = $props();

    const tableId = TableId.Transactions;
    const tableCellClass = getCellClass[tableId];

    // Use $derived to reactively get the transactions
    const transactionRecords = $derived(accountingData.value.transactions);

    // Create a map of account name to currency for quick lookup
    const accountToCurrency = $derived(
        new Map(
            accountingData.value.accounts.map((account) => [
                account.account,
                account.currency,
            ]),
        ),
    );

    // Get unique accounts from AccountRecords for autocomplete
    const uniqueAccounts = $derived(
        Array.from(
            new Set(
                accountingData.value.accounts
                    .map((a) => a.account)
                    .filter(Boolean),
            ),
        ),
    );

    const addTransaction = () => {
        accountingData.value = {
            ...accountingData.value,
            transactions: [
                ...accountingData.value.transactions,
                createTransactionRecord(),
            ],
        };
    };

    const addTransactionAndFocus = async () => {
        addTransaction();

        // Wait for DOM to update before focusing new cell
        // https://svelte.dev/docs/svelte/lifecycle-hooks#tick
        await tick();

        focusCell(tableCellClass, transactionRecords.length - 1, 0);
    };

    const addTransactionsAndFocus = async (n: number) => {
        const newTransactions = Array.from({ length: n }, () =>
            createTransactionRecord(),
        );

        accountingData.value = {
            ...accountingData.value,
            transactions: [
                ...accountingData.value.transactions,
                ...newTransactions,
            ],
        };

        // Wait for DOM to update before focusing new cell
        // https://svelte.dev/docs/svelte/lifecycle-hooks#tick
        await tick();

        focusCell(tableCellClass, transactionRecords.length - n, 0);
    };

    const removeTransaction = (i: number) => {
        accountingData.value = {
            ...accountingData.value,
            transactions: accountingData.value.transactions.filter(
                (_, idx) => idx !== i,
            ),
        };
    };

    const updateTransactionField = (
        // Row
        index: number,
        // Column
        field: keyof TransactionRecord,
        // Value
        value: string,
    ) => {
        // Iteratively build the new transactions list with the updated field
        const transactions = accountingData.value.transactions.map(
            (transaction, j) => {
                // Non-target records remain unchanged
                if (j !== index) {
                    return transaction;
                }

                // Update target record
                if (field in transaction) {
                    const updatedTransaction = {
                        ...transaction,
                        [field]: value,
                    };

                    // If updating the account field, also update the currency
                    if (field === "account") {
                        const currency = accountToCurrency.get(value) || "";
                        return { ...updatedTransaction, currency };
                    }

                    return updatedTransaction;
                }

                throw new Error(`Unknown field: ${field}`);
            },
        );

        accountingData.value = { ...accountingData.value, transactions };
    };

    const sortTransactionsByDay = () => {
        const sorted = [...accountingData.value.transactions].sort((a, b) => {
            const dayA = parseInt(a.day) || 0;
            const dayB = parseInt(b.day) || 0;
            return dayA - dayB;
        });

        accountingData.value = {
            ...accountingData.value,
            transactions: sorted,
        };
    };

    // Define column configurations for all columns
    const columns: TableConfig<TransactionRecord> = [
        {
            descriptor: "Day",
            cellClass: "cell-day",
            width: 12,
            index: 0,
            editable: true,
            field: "day",
            inputClass: "day-input",
        },
        {
            descriptor: "Description",
            cellClass: "cell-description",
            width: 36,
            index: 1,
            editable: true,
            field: "description",
            inputClass: "description-input",
            datalist: "list-descriptions",
        },
        {
            descriptor: "Spend",
            cellClass: "cell-spend",
            width: 26,
            index: 2,
            editable: true,
            field: "spend",
            inputClass: "spend-input",
        },
        {
            descriptor: "True Spend",
            cellClass: "cell-spend-corrected",
            width: 26,
            index: 3,
            editable: true,
            field: "spendCorrected",
            inputClass: "spend-corrected-input",
        },
        {
            descriptor: "Currency",
            cellClass: "cell-currency",
            width: 24,
            editable: false,
            renderBody: (transactionRecord: TransactionRecord) =>
                accountToCurrency.get(transactionRecord.account) || "",
        },
        {
            descriptor: "Account",
            field: "account",
            cellClass: "cell-account",
            width: 48,
            index: 4,
            editable: true,
            inputClass: "account-input",
            datalist: "list-accounts",
        },
        {
            descriptor: "Additional Notes",
            field: "additionalNotes",
            cellClass: "cell-additional-notes",
            width: 96,
            index: 5,
            editable: true,
            inputClass: "additional-notes-input",
        },
    ];
</script>

<Section {className}>
    <ButtonGroup class="mb-4">
        <Button color="light" onclick={addTransactionAndFocus}>
            Add Transaction
        </Button>
        <Button color="light" onclick={() => addTransactionsAndFocus(10)}>
            Add 10 Transactions
        </Button>
    </ButtonGroup>

    <Table
        class="spreadsheet-table transactions-table"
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
                <!-- Bit hacky as we are using descriptor as identifier -->
                <TableHeadCell
                    class={cellClass}
                    onclick={descriptor === "Day"
                        ? sortTransactionsByDay
                        : undefined}
                >
                    <p>{descriptor}</p>
                </TableHeadCell>
            {/each}
            <TableHeadCell class="cell-actions">
                <p></p>
            </TableHeadCell>
        </TableHead>
        <TableBody>
            {#each transactionRecords as transactionRecord, row}
                <TableBodyRow>
                    {#each columns as column}
                        {#if column.editable}
                            <TableBodyCell class={column.cellClass}>
                                <input
                                    type="text"
                                    class={tableCellClass +
                                        " " +
                                        column.inputClass}
                                    id="transaction-{column.field}-{row}"
                                    data-row={row}
                                    data-col={column.index}
                                    value={transactionRecord[column.field]}
                                    list={column.datalist}
                                    oninput={(e) =>
                                        updateTransactionField(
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
                                            transactionRecords.length,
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
                                    {column.renderBody(transactionRecord)}
                                </p>
                            </TableBodyCell>
                        {/if}
                    {/each}
                    <TableBodyCell class="cell-actions">
                        <Button
                            color="light"
                            class="delete-row-button"
                            onclick={() => removeTransaction(row)}
                        >
                            Remove
                        </Button>
                    </TableBodyCell>
                </TableBodyRow>
            {/each}
        </TableBody>
    </Table>

    <!-- Datalists for autocomplete -->
    <datalist id="list-descriptions">
        {#each AUTOCOMPLETE_DESCRIPTIONS as description}
            <option value={description}></option>
        {/each}
    </datalist>

    <datalist id="list-accounts">
        {#each uniqueAccounts as account}
            <option value={account}></option>
        {/each}
    </datalist>

    <ButtonGroup class="mt-4">
        <Button color="light" onclick={addTransactionAndFocus}>
            Add Transaction
        </Button>
        <Button color="light" onclick={() => addTransactionsAndFocus(10)}>
            Add 10 Transactions
        </Button>
    </ButtonGroup>
</Section>

<style>
    /* By default it seems the input text is slightly larger than 1em */
    input,
    p {
        font-size: 1em;
    }

    :global(.cell-day) {
        background-color: var(--color-grey);
    }

    :global(.cell-day:hover) {
        cursor: pointer;
    }
</style>
