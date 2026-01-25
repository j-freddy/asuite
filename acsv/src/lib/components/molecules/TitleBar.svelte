<script lang="ts">
    import { filePath } from "$lib/stores/file.svelte";
    import Toolbar from "./Toolbar.svelte";

    interface Props {
        height: number;
    }

    const { height }: Props = $props();

    const displayPath = $state(() => {
        return filePath.value ?? "Untitled.acsv";
    });

    // const displayPathWithModifiedIndicator = $state(() => {
    //     const path = displayPath();
    //     return path.endsWith("*") ? path : path + "*";
    // });
</script>

<div
    id="title-bar"
    class="top-0 w-full flex flex-col"
    style="height: {height}px;"
>
    <div
        id="file-path"
        class="flex items-center justify-center"
        data-tauri-drag-region
    >
        <p>{displayPath()}</p>
    </div>
    <!-- Toolbar: Open / Save section -->
    <Toolbar />
</div>

<style>
    #title-bar {
        background-color: var(--color-dark-grey);
        color: var(--color-light-grey);
    }

    #title-bar #file-path {
        height: 32px;
    }
</style>
