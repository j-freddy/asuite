<script lang="ts">
    import type { Snippet } from "svelte";

    interface Props {
        children: Snippet;
        id?: string;
        className?: string;
        draggable?: boolean;
    }

    const { children, id, className, draggable }: Props = $props();
</script>

<section {id} class={className} data-tauri-drag-region={draggable}>
    {@render children()}
</section>

<style>
    section {
        padding: 0 1rem;
    }
</style>
