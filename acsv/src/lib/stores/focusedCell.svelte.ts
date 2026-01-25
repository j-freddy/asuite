let _focusedCell = $state<FocusedCell | null>(null);

import { type FocusedCell } from "$lib/interfaces/focusedCell";

export const focusedCell = {
    get value() {
        return _focusedCell;
    },

    set value(value: FocusedCell | null) {
        _focusedCell = value;
    },
}
