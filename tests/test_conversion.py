import sys
import pandas as pd
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from currency_detector import detect_and_normalize_row, convert_currency_column

def test_currency_symbol_detection():
    assert detect_and_normalize_row("$50") == ("USD", 50.0)
    assert detect_and_normalize_row("€40.25") == ("EUR", 40.25)
    assert detect_and_normalize_row("1000 JPY") == ("JPY", 1000.0)
    
def test_vector_conversions():
    df = pd.DataFrame({
        "Price": ["$50", "€40", "InvalidText"]
    })
    
    # Unified conversion to USD base
    res = convert_currency_column(df, "Price", base_currency="USD")
    
    assert res.at[0, "Price_USD"] == 50.0
    assert res.at[1, "Price_USD"] is not None
    assert pd.isna(res.at[2, "Price_USD"])
