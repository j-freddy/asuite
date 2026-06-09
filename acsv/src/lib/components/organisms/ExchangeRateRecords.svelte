<script lang="ts">
    import type { AccountingData } from "$lib/interfaces/accountingData";
    import type { ExchangeRateRecord } from "$lib/interfaces/exchangeRateRecord";
    import { getCellClass, TableId } from "$lib/interfaces/focusedCell";
    import type { TableConfig } from "$lib/interfaces/tableConfig";
    import { accountingData } from "$lib/stores/acsv.svelte";
    import { DEFAULT_CURRENCY } from "$lib/utils/const";
    import { updateFocusedCellState } from "$lib/utils/DOMUtils";
    import { buildExchangeRateRecordsFromAccounts } from "$lib/utils/exchangeRateRecords";
    import {
        Table,
        TableBody,
        TableBodyCell,
        TableBodyRow,
        TableHead,
        TableHeadCell,
    } from "flowbite-svelte";

    interface Props {
        className?: string;
    }

    const { className }: Props = $props();

    const exchangeRateTableId = TableId.ExchangeRates;
    const exchangeRateTableCellClass = getCellClass[exchangeRateTableId];

    const exchangeRateRecords = $derived(
        accountingData.value.exchangeRates ?? [],
    );

    const quoteCurrencies = $derived(
        Array.from(
            new Set(
                accountingData.value.accounts
                    .map((account) => account.currency)
                    .filter(
                        (currency): currency is string =>
                            Boolean(currency) && currency !== DEFAULT_CURRENCY,
                    ),
            ),
        ),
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

    const updateExchangeRateField = (index: number, value: string) => {
        const exchangeRates = exchangeRateRecords.map((exchangeRate, j) => {
            if (j !== index) {
                return exchangeRate;
            }

            return {
                ...exchangeRate,
                exchangeRate: value,
            };
        });

        setAccountingData({ ...accountingData.value, exchangeRates });
    };

    const exchangeRateColumns: TableConfig<ExchangeRateRecord> = [
        {
            descriptor: "Currency",
            cellClass: "cell-currency",
            width: 36,
            editable: false,
            renderBody: (exchangeRateRecord: ExchangeRateRecord) =>
                exchangeRateRecord.quoteCurrency,
        },
        {
            descriptor: "Rate per 1 " + DEFAULT_CURRENCY,
            cellClass: "cell-exchange-rate",
            width: 36,
            index: 0,
            editable: true,
            field: "exchangeRate",
            inputClass: "exchange-rate-input",
        },
    ];
</script>

<Table
    class="spreadsheet-table exchange-rates-table {className}"
    onfocusin={(e) => updateFocusedCellState(e, exchangeRateTableId)}
>
    <colgroup>
        {#each exchangeRateColumns as { width }}
            <col class="w-{width}" />
        {/each}
    </colgroup>
    <TableHead>
        {#each exchangeRateColumns as { descriptor, cellClass }}
            <TableHeadCell class={cellClass}>
                <p>{descriptor}</p>
            </TableHeadCell>
        {/each}
    </TableHead>
    <TableBody>
        {#each quoteCurrencies as currency, row}
            {@const exchangeRateRecord = exchangeRateRecords[row]}
            <TableBodyRow>
                {#each exchangeRateColumns as column}
                    {#if column.editable}
                        <TableBodyCell class={column.cellClass}>
                            <input
                                type="text"
                                class={exchangeRateTableCellClass +
                                    " " +
                                    column.inputClass}
                                id="exchange-rate-{column.field}-{row}"
                                data-row={row}
                                data-col={column.index}
                                value={exchangeRateRecord[column.field]}
                                oninput={(e) =>
                                    updateExchangeRateField(
                                        row,
                                        (e.target as HTMLInputElement).value,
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
                                1 {exchangeRateRecord.baseCurrency} = ? {column.renderBody(
                                    exchangeRateRecord,
                                )}
                            </p>
                        </TableBodyCell>
                    {/if}
                {/each}
            </TableBodyRow>
        {/each}
    </TableBody>
</Table>
