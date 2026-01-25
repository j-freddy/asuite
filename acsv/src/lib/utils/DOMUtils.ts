import { getCellClass, type TableId } from "$lib/interfaces/focusedCell";
import { focusedCell } from "$lib/stores/focusedCell.svelte";

export function focusCell(cellClass: string, row: number, col: number): void {
    const selector = `.${cellClass}[data-row="${row}"][data-col="${col}"]`;
    const cellElement = document.querySelector(selector) as HTMLElement | null;

    if (cellElement && typeof cellElement.focus === "function") {
        cellElement.focus();
    }
}

export function onCellKeyDown(
    e: KeyboardEvent,
    cellClass: string,
    row: number,
    col: number,
    numRows: number,
    numCols: number,
): void {
    if (!(e.altKey && e.metaKey)) {
        return;
    }

    let targetRow = row;
    let targetCol = col;

    switch (e.key) {
        case "ArrowRight":
            targetCol = Math.min(col + 1, numCols - 1);
            e.preventDefault();
            focusCell(cellClass, targetRow, targetCol);
            break;

        case "ArrowLeft":
            targetCol = Math.max(col - 1, 0);
            e.preventDefault();
            focusCell(cellClass, targetRow, targetCol);
            break;

        case "ArrowUp":
            targetRow = Math.max(row - 1, 0);
            e.preventDefault();
            focusCell(cellClass, targetRow, col);
            break;

        case "ArrowDown":
            targetRow = Math.min(row + 1, numRows - 1);
            e.preventDefault();
            focusCell(cellClass, targetRow, col);
            break;
    }
}

export function updateFocusedCellState(event: FocusEvent, tableId: TableId): void {
    console.log(`Update focused cell state for tableId: ${tableId}`);

    const target = event.target as HTMLElement;

    console.log(target.classList)

    if (target.classList.contains(getCellClass[tableId])) {
        console.log(target.dataset.row);
        console.log(target.dataset.col);

        const row = parseInt(target.dataset.row || "NaN");
        const col = parseInt(target.dataset.col || "NaN");

        if (!isNaN(row) && !isNaN(col)) {
            focusedCell.value = {
                tableId: tableId,
                row,
                col,
            };
        } else {
            focusedCell.value = null;
        }
    } else {
        focusedCell.value = null;
    }
}
