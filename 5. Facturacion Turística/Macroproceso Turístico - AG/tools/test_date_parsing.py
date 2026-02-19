import pandas as pd
from dateutil import parser

# Sample from D110.xls inspection
date_str = 'Tue Feb 03 2026 00:00:00 GMT+0000 (Coordinated Universal Time)'

print(f"Testing parsing for: '{date_str}'")

# 1. Pandas Default
print("\n--- Pandas Default ---")
try:
    dt = pd.to_datetime(date_str)
    print(f"Success: {dt} (Type: {type(dt)})")
except Exception as e:
    print(f"Failed: {e}")

# 2. Dateutil (Pandas fallback)
print("\n--- Dateutil ---")
try:
    dt = parser.parse(date_str)
    print(f"Success: {dt} (Type: {type(dt)})")
except Exception as e:
    print(f"Failed: {e}")

# 3. Pandas with format (strict) - Hard to guess precise format with variable timezone names
# But let's try stripping the suffix
print("\n--- Strip Suffix Strat ---")
try:
    # Remove " GMT..." part
    clean_str = date_str.split(' GMT')[0]
    print(f"Cleaned string: '{clean_str}'")
    dt = pd.to_datetime(clean_str)
    print(f"Success: {dt}")
except Exception as e:
    print(f"Failed: {e}")
