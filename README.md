# AI Currency Converter: Mixed Prices, One Base, Honest Limits

A command line sketch that detects currency in a messy pandas price column with regex first, asks a language model for ambiguous phrases, fetches exchange rates once, and converts locally to a base currency.

Write-up with honest limits: https://muhammadrauf.com/ai-currency-converter-mixed-currencies-pandas/

## Honest scope

- Credit: regex first, rates fetched once, arithmetic local, rate direction correct for USD base, original column preserved, temperature zero.
- Any three letters become a currency code, verified: 50 bucks BUC, 50 dollars DOL, 100 yuan YUA, the price is 50 THE. The AI fallback is never reached for ordinary words. No ISO 4217 allowlist. A$, C$ and HK$ all read as USD, verified. Yen sign always JPY.
- Signs and formats rewrite amounts, verified: -$50 and ($50) become positive 50, 1.234,56 EUR format converts to 1.34 dollars, $50k is 50, $1.2M is 1.2, ranges take the first value, typed floats are erased, micro amounts round to 0.00 per row.
- The AI path cannot return an answer: json is never imported in the detector, a valid stubbed reply returned None, verified. Client per row, no cache, timeout, retry or cost ceiling, reply unvalidated. Package init is leftover regex generator code from another project.
- Rates keep no date, provider or values. Historical conversion from the plan is not implemented. Static fallback is undated, unlabelled, six currencies, and USD based regardless of requested base: EUR conversion reuses USD arithmetic, verified. Error payload returns empty rates and blanks every row, verified.
- Every failure becomes the same uncounted blank under a success celebration. Missing column still writes output and celebrates. Row loop, not vectorized. README and licence were empty.
- The single test cannot import the module as committed, verified, calls the real rate API unmocked, and asserts only that the euro result is not None.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Currency-Converter.git
cd AI-Currency-Converter
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.currency_detector prices.csv --col Price --base USD --output converted_dataset.csv
```

## Usage

Treat the converted column as a draft. Count blanks against the source, spot check negatives, European decimals and dollar variants, and record which rates and rate date produced the file before summing.

## Testing

Syntax checks passed on all four Python files on 28 December 2026. Detector and converter executed directly with pandas and stubbed dependencies covering symbols, three letter code invention, dollar variants, negatives, accounting parentheses, European decimals, magnitudes, ranges, typed numeric erasure, EUR base against USD fallback rates, missing column, valid stubbed AI reply returning blank, rate API failure shapes, and test import failure. Existing test suite not run, pytest, the model library and dotenv are not installed. No live model and no live rate API called.

## Build order

1. Validate codes against a real ISO 4217 allowlist.
2. Resolve dollar variants and yen sign by source context.
3. Fix sign, accounting parentheses and decimal conventions.
4. Handle magnitudes, ranges and typed numeric input.
5. Import json, validate AI replies, cache identical phrases.
6. Record rate date, provider and values with the output.
7. Make fallback base aware, dated and labelled in output.
8. Support historical rates from the transaction date column.
9. Add detected currency, rate and status columns, count blanks.
10. Fix the test import, mock rates, test failure paths.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep failure behaviour explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
