<script lang="ts">
    import Divider from "$lib/components/atoms/Divider.svelte";
    import AccountRecords from "$lib/components/organisms/AccountRecords.svelte";
    import Info from "$lib/components/organisms/Info.svelte";
    import TransactionRecords from "$lib/components/organisms/TransactionRecords.svelte";
</script>

<!-- Info: Year / Month section -->
<Info className="mt-4" />

<Divider />

<!-- Account Records section -->
<AccountRecords />

<Divider />

<!-- Transaction Records section -->
<TransactionRecords className="mb-4" />
