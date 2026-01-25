<script lang="ts">
    import { Modal } from "flowbite-svelte";

    interface Props {
        open: boolean;
        title: string;
        message: string;
        id?: string;
        className?: string;
    }

    let { open = $bindable(false), title, message }: Props = $props();
</script>

<Modal bind:open {title} size="md">
    {message}
</Modal>
