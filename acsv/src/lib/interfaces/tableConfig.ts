type BaseColumnConfig<Record> = {
    descriptor: string;
    cellClass: string;
    width: number;
};

type ColumnConfig<Record> =
    | (BaseColumnConfig<Record> & {
        editable: true;
        field: keyof Record;
        // Needed to track key navigation (arrow keys) between cells
        index: number;
        inputClass: string;
        // Input suggestions for autocomplete
        datalist?: string;
    })
    | (BaseColumnConfig<Record> & {
        editable: false;
        renderBody: (record: Record) => string;
    });

export type TableConfig<Record> = ColumnConfig<Record>[];
