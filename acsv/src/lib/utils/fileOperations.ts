import { accountingData, markAsSaved, parseFileContents } from "$lib/stores/acsv.svelte";
import { filePath } from "$lib/stores/file.svelte";
import { parseAccountingDataToACSV } from "$lib/utils/parseACSV";
import { readTextFile, writeTextFile } from "@tauri-apps/plugin-fs";

export const openFile = async (
    path: string,
    showException: (title: string, message: string) => void
) => {
    let fileContents: string;
    
    try {
        fileContents = await readTextFile(path);
        console.log(`File read: ${path}`);
    } catch (err: unknown) {
        const errorMessage =
            err instanceof Error ? err.message : String(err);
        const errorSummary = "Failed to read file";
        console.log(`${errorSummary}: ${errorMessage}`);
        showException(errorSummary, errorMessage);
        return;
    }

    try {
        parseFileContents(fileContents);
        console.log("File contents parsed and store updated");
        filePath.value = path;
        markAsSaved(accountingData.value);
    } catch (err) {
        const errorMessage =
            err instanceof Error ? err.message : String(err);
        const errorSummary = "Failed to parse file";
        console.log(`${errorSummary}: ${errorMessage}`);
        showException(errorSummary, errorMessage);
    }
};

export const saveFile = async (
    path: string,
    showException: (title: string, message: string) => void
) => {
    // Read current accounting data from the store and convert to ACSV
    try {
        const acsvContents = parseAccountingDataToACSV(
            accountingData.value,
        );
        await writeTextFile(path, acsvContents);
        console.log("File saved");
        filePath.value = path;
        markAsSaved(accountingData.value);
    } catch (err) {
        const errorMessage =
            err instanceof Error ? err.message : String(err);
        const errorSummary = "Failed to save file";
        console.log(`${errorSummary}: ${errorMessage}`);
        showException(errorSummary, errorMessage);
    }
};
