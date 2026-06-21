import { DEFAULT_CURRENCY } from "$lib/utils/const";
import type { AccountRecord } from "$lib/interfaces/accountRecord";
import type { ExchangeRateRecord } from "$lib/interfaces/exchangeRateRecord";

export const buildExchangeRateRecordsFromAccounts = (
    accounts: AccountRecord[],
    exchangeRates: ExchangeRateRecord[] = [],
): ExchangeRateRecord[] => {
    console.log("Calling buildExchangeRateRecordsFromAccounts")

    const quoteCurrencies = Array.from(
        new Set(
            accounts
                .map((account) => account.currency)
                .filter(
                    (currency) => currency !== DEFAULT_CURRENCY && currency !== "",
                ),
        ),
    );

    const exchangeRateByQuoteCurrency = new Map(
        exchangeRates.map((exchangeRate) => [
            exchangeRate.quoteCurrency,
            exchangeRate.exchangeRate,
        ]),
    );

    return quoteCurrencies.map((quoteCurrency) => ({
        baseCurrency: DEFAULT_CURRENCY,
        quoteCurrency,
        exchangeRate: exchangeRateByQuoteCurrency.get(quoteCurrency) ?? "",
    }));
};
