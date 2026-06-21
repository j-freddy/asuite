import type { ExchangeRateRecord } from "$lib/interfaces/exchangeRateRecord";
import { DEFAULT_CURRENCY } from "$lib/utils/const";

export interface ExchangeRateTableData {
    quoteCurrencies: string[];
    exchangeRateByQuoteCurrency: Map<string, ExchangeRateRecord>;
}

export const deriveExchangeRateTableData = (
    accounts: { currency: string }[],
    exchangeRates: ExchangeRateRecord[] = [],
): ExchangeRateTableData => {
    const quoteCurrencies = Array.from(
        new Set(
            accounts
                .map((account) => account.currency)
                .filter(
                    (currency): currency is string =>
                        Boolean(currency) && currency !== DEFAULT_CURRENCY,
                ),
        ),
    );

    const exchangeRateByQuoteCurrency = new Map(
        exchangeRates.map((exchangeRate) => [
            exchangeRate.quoteCurrency,
            exchangeRate,
        ]),
    );

    return {
        quoteCurrencies,
        exchangeRateByQuoteCurrency,
    };
};
