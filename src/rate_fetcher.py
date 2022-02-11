"""
Day 068 - AI Currency Converter
src/rate_fetcher.py

Fetches exchange rates from open API endpoints with local static fallbacks.
"""

import requests
from typing import Dict

def fetch_exchange_rates(base: str = "USD") -> Dict[str, float]:
    """
    Downloads exchange rates relative to base currency.
    Returns standard mock dictionary on failure or key limits.
    """
    url = f"https://open.er-api.com/v6/latest/{base}"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            return data.get("rates", {})
    except Exception as e:
        print(f"⚠️ Exchange rates API lookup failed: {e}. Using static rates.")
        
    # Static exchange rate fallback values
    return {
        "USD": 1.0,
        "EUR": 0.92,
        "GBP": 0.79,
        "JPY": 155.0,
        "CAD": 1.36,
        "AUD": 1.50
    }
