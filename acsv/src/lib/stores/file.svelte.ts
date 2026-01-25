let _filePath = $state<string | null>(null);

export const filePath = {
    get value() {
        return _filePath;
    },

    set value(value: string | null) {
        _filePath = value;
    },
}
