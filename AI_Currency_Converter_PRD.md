# Product Requirements Document (PRD)

**Project Title:** Day 068 - AI Currency Converter
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** FinOps, E-commerce Analysts.

## 1. Executive Summary & Objective
Datasets containing mixed currencies (e.g., `["$50", "€40", "1000 JPY"]`) are a nightmare to sum. The "AI Currency Converter" identifies the currency symbol or string, strips it, converts it to a unified base currency (e.g., USD) using a live exchange rate API, and outputs a clean `float` column.

## 2. Core Features & Capabilities
- **Symbol Recognition:** Uses AI or regex to reliably identify currency from strings (e.g., "50 bucks" -> USD).
- **Exchange Rate API:** Hooks into a free API (like `exchangerate-api.com`) to get live or historical conversion rates.
- **Vectorized Conversion:** Applies the conversion mathematically via Pandas rather than asking the LLM to do math (which LLMs are bad at).

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Pandas Custom Accessor or Transformer.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`, `requests`.

### 3.1 Required Directory Structure
```text
Day_068_AI_Currency_Converter/
├── Day_068_AI_Currency_Converter_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── currency_detector.py
│   └── rate_fetcher.py
└── tests/
    ├── __init__.py
    └── test_conversion.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Finance Data" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup currency converter`.
  - **Commit 2:** Message: `Add regex and AI detection for currency symbols`.
  - **Commit 3:** Message: `Add live exchange rate fetching and vector math`.

## 5. Security & Edge Cases
- **Historical Accuracy:** Converting 2015 Euros using 2024 exchange rates is financially inaccurate. The script should (optionally) look at a `Date` column in the row to fetch historical rates.
