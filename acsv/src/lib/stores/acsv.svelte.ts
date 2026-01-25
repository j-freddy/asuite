import { type AccountingData } from "../interfaces/accountingData";
import { parseACSVToAccountingData } from "$lib/utils/parseACSV";
import { invoke } from "@tauri-apps/api/core";
import { defaultAccountingData } from "$lib/utils/factories";

let _accountingData = $state<AccountingData>(defaultAccountingData());
let _lastSavedData = $state<string>(JSON.stringify(defaultAccountingData()));

// Migrating writable to $state: Use a box
// https://www.youtube.com/watch?v=qI31XOrBuY0
export const accountingData = {
    get value() {
        return _accountingData;
    },

    set value(value: AccountingData) {
        _accountingData = value;
    },

    get numAccounts() {
        return _accountingData.accounts.length;
    },

    get numTransactions() {
        return _accountingData.transactions.length;
    }
}

export function initialiseDocumentState() {
    $effect(() => {
        const currentData = JSON.stringify(_accountingData);
        // TODO This should be a state so we can have title bar
        // displayPathWithModifiedIndicator
        const hasChanges = currentData !== _lastSavedData;

        invoke("set_document_edited", { value: hasChanges }).catch(console.error);
        
        console.log(`Document edited state: ${hasChanges}`);
        console.log(`Last saved data: ${_lastSavedData}`);
    });
}

export function markAsSaved(data: AccountingData) {
    _lastSavedData = JSON.stringify(data);
    invoke("set_document_edited", { value: false }).catch(console.error);
    console.log(`Document marked as saved: ${_lastSavedData}`);
}

export function parseFileContents(contents: string): void {
    let result = parseACSVToAccountingData(contents);
    _accountingData = result;
}
