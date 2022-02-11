"""
Day 068 - AI Currency Converter
src/currency_detector.py

Identifies currency symbols/text and applies vectorized conversions inside pandas.
CLI entry point.
"""

import os
import sys
import re
import argparse
import pandas as pd
from pathlib import Path
import openai
from dotenv import load_dotenv

from .rate_fetcher import fetch_exchange_rates

load_dotenv()

# Common regex symbols
SYMBOLS_MAP = {
    "$": "USD",
    "€": "EUR",
    "£": "GBP",
    "¥": "JPY",
    "円": "JPY"
}

def parse_currency_with_ai(value_str: str) -> tuple:
    """Queries OpenAI to extract the currency code and number from ambiguous phrases."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        return None, None
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are a Financial Data Normalizer.\n"
        "Analyze the currency string. Extract the ISO-4217 code (USD, EUR, GBP, JPY, CAD, etc.) and the numeric value.\n"
        "Return a JSON object containing exactly:\n"
        "  'currency_code': string\n"
        "  'amount': float"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": value_str}
            ],
            temperature=0.0,
            response_format={"type": "json_object"}
        )
        data = json.loads(response.choices[0].message.content.strip())
        return data.get("currency_code"), data.get("amount")
    except Exception:
        return None, None

def detect_and_normalize_row(val: str) -> tuple:
    """Regex-first parser to detect currency code and float values."""
    if not isinstance(val, str) or not val.strip():
        return None, None
        
    val_clean = val.strip()
    
    # 1. Check symbols first
    for sym, code in SYMBOLS_MAP.items():
        if sym in val_clean:
            # Extract number
            nums = re.findall(r"[-+]?\d*\.\d+|\d+", val_clean.replace(",", ""))
            if nums:
                return code, float(nums[0])
                
    # 2. Check trailing code words like 'JPY', 'USD'
    match = re.search(r"([A-Za-z]{3})", val_clean)
    if match:
        code = match.group(1).upper()
        nums = re.findall(r"[-+]?\d*\.\d+|\d+", val_clean.replace(",", ""))
        if nums:
            return code, float(nums[0])
            
    # 3. AI Fallback for expressions like '50 bucks'
    ai_code, ai_val = parse_currency_with_ai(val_clean)
    if ai_code and ai_val is not None:
        return ai_code.upper(), ai_val
        
    return None, None

def convert_currency_column(df: pd.DataFrame, target_col: str, base_currency: str = "USD") -> pd.DataFrame:
    """Applies rates to resolve amounts to base_currency."""
    df = df.copy()
    if target_col not in df.columns:
        print(f"❌ Column '{target_col}' not in dataset.")
        return df
        
    rates = fetch_exchange_rates(base_currency)
    
    converted_vals = []
    
    for val in df[target_col]:
        code, amount = detect_and_normalize_row(val)
        if code and amount is not None:
            # Get rate from rate_fetcher relative to base_currency (e.g. how many units of code equal 1 base_currency)
            # rate = code / base_currency => base = code / rate
            rate = rates.get(code)
            if rate:
                converted_vals.append(round(amount / rate, 2))
            else:
                converted_vals.append(None)
        else:
            converted_vals.append(None)
            
    df[f"{target_col}_{base_currency}"] = converted_vals
    return df

def main():
    parser = argparse.ArgumentParser(description="AI Currency Converter")
    parser.add_argument("file", type=Path, help="CSV/JSON dataset path.")
    parser.add_argument("--col", "-c", required=True, help="Column containing messy currency strings.")
    parser.add_argument("--base", "-b", default="USD", help="Target base currency (default: USD).")
    parser.add_argument("--output", "-o", type=Path, default=Path("converted_dataset.csv"), help="Output CSV dataset.")
    
    args = parser.parse_args()
    
    if not args.file.exists():
        print(f"❌ File not found at {args.file}")
        sys.exit(1)
        
    df = pd.read_csv(args.file) if args.file.suffix.lower() == ".csv" else pd.read_json(args.file)
    
    print(f"⚙️ Running currency conversions for column '{args.col}' to base '{args.base}'...")
    result_df = convert_currency_column(df, args.col, args.base)
    
    result_df.to_csv(args.output, index=False)
    print(f"🎉 Conversion completed! Output written to: {args.output}")

if __name__ == "__main__":
    main()
