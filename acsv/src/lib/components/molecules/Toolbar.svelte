<script lang="ts">
    import { filePath } from "$lib/stores/file.svelte";
    import { ICON_SIZE } from "$lib/utils/const";
    import {
        openFile as _openFile,
        saveFile as _saveFile,
    } from "$lib/utils/fileOperations";
    import Icon from "@iconify/svelte";
    import { open, save } from "@tauri-apps/plugin-dialog";
    import { Button, ButtonGroup } from "flowbite-svelte";
    import Section from "../atoms/Section.svelte";
    import UIExceptionAlert from "./UIExceptionAlert.svelte";

    interface Props {
        className?: string;
    }

    const { className }: Props = $props();

    const acsvFilter = {
        name: "ACSV",
        extensions: ["acsv"],
    };

    const exceptionAlert = $state({
        open: false,
        title: "",
        message: "",
    });

    const showException = (title: string, message: string) => {
        exceptionAlert.title = title;
        exceptionAlert.message = message;
        exceptionAlert.open = true;
    };

    const openFile = async () => {
        const path: string | null = await open({
            multiple: false,
            directory: false,
            filters: [acsvFilter],
        });

        console.log(`File selected: ${path}`);

        if (!path) {
            return;
        }

        await _openFile(path, showException);
    };

    const saveFile = async () => {
        if (filePath.value === null) {
            return;
        }

        console.log(`Saving to existing file path: ${filePath.value}`);

        await _saveFile(filePath.value, showException);
    };

    const saveAsFile = async () => {
        const path = await save({
            filters: [acsvFilter],
        });

        console.log(`File save path: ${path}`);

        if (!path) {
            return;
        }

        await _saveFile(path, showException);
    };
</script>

<Section {className} draggable>
    <ButtonGroup>
        <Button color="dark" onclick={openFile}>
            <Icon icon="material-symbols:folder-open" width={ICON_SIZE} />
            <p class="pl-2">Open</p>
        </Button>
        <Button
            color="dark"
            disabled={filePath.value === null}
            onclick={saveFile}
        >
            <Icon icon="material-symbols:save" width={ICON_SIZE} />
            <p class="pl-2">Save</p>
        </Button>
        <Button color="dark" onclick={saveAsFile}>
            <Icon icon="material-symbols:save-as" width={ICON_SIZE} />
            <p class="pl-2">Save As</p>
        </Button>
    </ButtonGroup>
</Section>

<UIExceptionAlert
    bind:open={exceptionAlert.open}
    title={exceptionAlert.title}
    message={exceptionAlert.message}
/>
