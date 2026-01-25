<script lang="ts">
    import { accountingData } from "$lib/stores/acsv.svelte";
    import { focusedCell } from "$lib/stores/focusedCell.svelte";
    import { ICON_SIZE } from "$lib/utils/const";
    import Icon from "@iconify/svelte";

    interface Props {
        height: number;
    }

    const { height }: Props = $props();

    const tableId = $derived(focusedCell.value?.tableId ?? "No cell focused");

    const position = $derived(() => {
        if (
            focusedCell.value === null ||
            focusedCell.value.row === undefined ||
            focusedCell.value.col === undefined
        ) {
            return null;
        }

        return `Row ${focusedCell.value.row + 1}, Col ${focusedCell.value.col + 1}`;
    });
</script>

<div
    id="footer"
    class="bottom-0 w-full flex items-center"
    style="height: {height}px;"
>
    <div class="flex-1"></div>
    <div class="flex">
        <Icon icon="material-symbols:table-chart" width={ICON_SIZE} />
        <p class="pl-2">
            <span>{tableId}</span>
            {#if position()}
                <span>{position()}</span>
            {/if}
        </p>
    </div>
    <div class="flex-1 flex justify-end items-center">
        <Icon icon="material-symbols:wallet" width={ICON_SIZE} />
        <p class="pl-2 pr-4">
            Accounts: {accountingData.numAccounts}
        </p>
        <Icon icon="material-symbols:receipt-long" width={ICON_SIZE} />
        <p class="pl-2 pr-8">
            Transactions: {accountingData.numTransactions}
        </p>
    </div>
</div>

<style>
    #footer {
        background-color: var(--color-dark-grey);
        color: var(--color-light-grey);
    }
</style>
