<script lang="ts">
    import type { Snippet } from "svelte";

    interface Props {
        children: Snippet;
        height: number;
        className?: string;
    }

    const { height, className, children }: Props = $props();
</script>

<div
    class="scrollable-container overflow-y-auto overscroll-none {className}"
    style="height: {height}px;"
>
    {@render children()}
</div>

<style>
    .scrollable-container {
        scrollbar-width: thin;
    }
</style>
