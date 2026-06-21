<script lang="ts">
    import type { ExchangeRateRecord } from "$lib/interfaces/exchangeRateRecord";
    import { getCellClass, TableId } from "$lib/interfaces/focusedCell";
    import type { TableConfig } from "$lib/interfaces/tableConfig";
    import { accountingData } from "$lib/stores/acsv.svelte";
    import { DEFAULT_CURRENCY } from "$lib/utils/const";
    import { updateFocusedCellState } from "$lib/utils/DOMUtils";
    import { deriveExchangeRateTableData } from "$lib/utils/exchangeRateDerivations";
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

    const exchangeRateTableData = $derived(
        deriveExchangeRateTableData(
            accountingData.value.accounts,
            accountingData.value.exchangeRates,
        ),
    );

    const updateExchangeRateField = (quoteCurrency: string, value: string) => {
        const exchangeRates = exchangeRateTableData.quoteCurrencies.map(
            (currency) => ({
                baseCurrency: DEFAULT_CURRENCY,
                quoteCurrency: currency,
                exchangeRate:
                    currency === quoteCurrency
                        ? value
                        : (exchangeRateTableData.exchangeRateByQuoteCurrency.get(
                              currency,
                          )?.exchangeRate ?? ""),
            }),
        );

        accountingData.value = {
            ...accountingData.value,
            exchangeRates,
        };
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
        {#each exchangeRateTableData.quoteCurrencies as quoteCurrency, row}
            {@const exchangeRateRecord =
                exchangeRateTableData.exchangeRateByQuoteCurrency.get(
                    quoteCurrency,
                ) ?? {
                    baseCurrency: DEFAULT_CURRENCY,
                    quoteCurrency,
                    exchangeRate: "",
                }}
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
                                        quoteCurrency,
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
                                {column.renderBody(exchangeRateRecord)}
                            </p>
                        </TableBodyCell>
                    {/if}
                {/each}
            </TableBodyRow>
        {/each}
    </TableBody>
</Table>
