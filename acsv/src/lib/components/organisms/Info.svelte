<script lang="ts">
    import { accountingData } from "$lib/stores/acsv.svelte";
    import { Input, Label } from "flowbite-svelte";
    import Section from "../atoms/Section.svelte";

    interface Props {
        className?: string;
    }

    const { className }: Props = $props();

    // Use $derived to reactively get the accounting data
    const localAccountingDataSnapshot = $derived(accountingData.value);

    function setYear(e: Event) {
        const v = (e.target as HTMLInputElement).value;
        accountingData.value = {
            ...accountingData.value,
            year: v,
        };
    }

    function setMonth(e: Event) {
        const v = (e.target as HTMLInputElement).value;
        accountingData.value = {
            ...accountingData.value,
            month: v,
        };
    }
</script>

<Section className="flex {className}">
    <!-- Year -->
    <div class="mr-4">
        <Label for="year" class="mb-2">Year</Label>
        <Input
            type="number"
            id="year"
            required
            value={localAccountingDataSnapshot.year ?? ""}
            oninput={setYear}
        />
    </div>

    <!-- Month -->
    <div>
        <Label for="month" class="mb-2">Month</Label>
        <Input
            type="number"
            id="month"
            min="1"
            max="12"
            required
            value={localAccountingDataSnapshot.month ?? ""}
            oninput={setMonth}
        />
    </div>
</Section>

<style>
    :global(input) {
        width: 128px;
    }
</style>
