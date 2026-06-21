import type { AccountingData, MaybeAccountingData } from "../interfaces/accountingData";
import type { AccountRecord } from "$lib/interfaces/accountRecord";
import type { ExchangeRateRecord } from "$lib/interfaces/exchangeRateRecord";
import type { TransactionRecord } from "$lib/interfaces/transactionRecord";
import { buildExchangeRateRecordsFromAccounts } from "$lib/utils/exchangeRateRecords";

// Glorified version of line.split(",") that handles cases where commas are
// inside quotes
function parseCSVLine(line: string): string[] {
    const columns: string[] = [];

    let current = "";
    let inQuotes = false;

    for (let i = 0; i < line.length; i++) {
        const char = line[i];
        const next = line[i + 1];

        // Case: If user uses " within a CSV field that is quoted, it is
        // represented as ""
        if (inQuotes && char === '"' && next === '"') {
            current += '"';
            // Skip escaped quote
            i++;
        // Case: Toggle in quotes state
        } else if (char === '"') {
            inQuotes = !inQuotes;
        // Case: Comma outside quotes indicates new column
        } else if (char === "," && !inQuotes) {
            columns.push(current.trim());
            current = "";
        // Case: Regular character, comma inside quotes etc.
        } else {
            current += char;
        }
    }

    // Push last column that is not separated by a comma
    columns.push(current.trim());

    return columns;
}

function serialiseCSVField(value: string): string {
    // Only quote if necessary: if value contains quote ("), comma (,) or
    // newline (\n)
    if (/[",\n]/.test(value)) {
        return `"${value.replaceAll('"', '""')}"`;
    }

    return value;
}

function serialiseAlwaysQuotedCSVField(value: string): string {
    return `"${value.replaceAll('"', '""')}"`;
}


export function parseACSVToAccountingData(contents: string): AccountingData {
    const maybeAccountingData: MaybeAccountingData = {
        accounts: [],
        exchangeRates: [],
        transactions: [],
    };

    const lines = contents.split(/\r?\n/);
    let section: string | null = null;

    for (let lineNumber = 0; lineNumber < lines.length; lineNumber++) {
        const trimmedLine = lines[lineNumber].trim();

        if (!trimmedLine) continue;

        if (trimmedLine.startsWith("#")) {
            section = trimmedLine.slice(2);

            if (
                section === "Accounts" ||
                section === "Exchange Rates" ||
                section === "Transactions"
            ) {
                // Skip CSV header line
                lineNumber++;
            }
            continue;
        }

        switch (section) {
            case "Info": {
                const [key, value] = trimmedLine.split(":").map((p) => p.trim());

                switch (key) {
                    case "year":
                        maybeAccountingData.year = value;
                        break;
                    case "month":
                        maybeAccountingData.month = value;
                        break;
                    default:
                        throw new Error(
                            `Failed to parse line ${lineNumber + 1}: Unknown key in Info section (key: ${key})`
                        );
                }

                break;
            }

            case "Accounts": {
                const columns = parseCSVLine(trimmedLine);

                const accountRecord: AccountRecord = {
                    account: columns[0],
                    currency: columns[1],
                    amountBefore: columns[2],
                    amountAfter: columns[3],
                };

                maybeAccountingData.accounts.push(accountRecord);

                continue;
            }

            case "Exchange Rates": {
                const columns = parseCSVLine(trimmedLine);

                const exchangeRateRecord: ExchangeRateRecord = {
                    baseCurrency: columns[0],
                    quoteCurrency: columns[1],
                    exchangeRate: columns[2],
                };

                maybeAccountingData.exchangeRates?.push(exchangeRateRecord);

                continue;
            }

            case "Transactions": {
                const columns = parseCSVLine(trimmedLine);

                const transactionRecord: TransactionRecord = {
                    day: columns[0],
                    description: columns[1],
                    spend: columns[2],
                    spendCorrected: columns[3],
                    account: columns[4],
                    additionalNotes: columns[5],
                };

                maybeAccountingData.transactions.push(transactionRecord);

                continue;
            }
        }
    }

    const requiredFields: (keyof MaybeAccountingData)[] = ["year", "month"];

    for (const field of requiredFields) {
        if (maybeAccountingData[field] === undefined) {
            throw new Error(`Missing required field in Info section: ${String(field)}`);
        }
    }

    const accountingData: AccountingData = {
        // Asserted above that year is present
        year: maybeAccountingData.year!,
        // Asserted above that month is present
        month: maybeAccountingData.month!,
        accounts: maybeAccountingData.accounts,
        exchangeRates: buildExchangeRateRecordsFromAccounts(
            maybeAccountingData.accounts,
            maybeAccountingData.exchangeRates,
        ),
        transactions: maybeAccountingData.transactions,
    };

    return accountingData;
}

export function parseAccountingDataToACSV(accountingData: AccountingData): string {
    const lines: string[] = [];

    // Info
    lines.push("# Info");
    lines.push(`year: ${accountingData.year}`);
    lines.push(`month: ${accountingData.month}`);

    // Accounts
    lines.push("# Accounts");
    lines.push("account,currency,amount_before,amount_after");

    for (const account of accountingData.accounts) {
        lines.push(
            [
                serialiseCSVField(account.account),
                serialiseCSVField(account.currency),
                serialiseCSVField(account.amountBefore),
                serialiseCSVField(account.amountAfter),
            ].join(",")
        );
    }

    // Exchange Rates
    lines.push("# Exchange Rates");
    lines.push("base_currency,quote_currency,exchange_rate");

    for (const exchangeRate of buildExchangeRateRecordsFromAccounts(
        accountingData.accounts,
        accountingData.exchangeRates,
    )) {
        lines.push(
            [
                serialiseCSVField(exchangeRate.baseCurrency),
                serialiseCSVField(exchangeRate.quoteCurrency),
                serialiseCSVField(exchangeRate.exchangeRate),
            ].join(",")
        );
    }

    // Transactions
    lines.push("# Transactions");
    lines.push("day,description,spend,spend_corrected,account,additional_notes");

    for (const transaction of accountingData.transactions) {
        lines.push(
            [
                serialiseCSVField(transaction.day),
                serialiseCSVField(transaction.description),
                serialiseCSVField(transaction.spend),
                serialiseCSVField(transaction.spendCorrected),
                serialiseCSVField(transaction.account),
                // Always quote additional notes for consistency and readability
                serialiseAlwaysQuotedCSVField(transaction.additionalNotes),
            ].join(",")
        );
    }

    // EOF newline
    lines.push("");
    return lines.join("\n");
}
