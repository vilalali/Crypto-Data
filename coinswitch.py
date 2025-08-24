import os
import requests
import time
import calendar
from datetime import datetime, timedelta

# --- Config ---
symbols = [
    "BTC/INR", "ETH/INR", "XRP/INR", "BNB/INR", "SOL/INR", "TRX/INR", "DOGE/INR",
    "ADA/INR", "LINK/INR", "HYPE/INR", "XLM/INR", "SUI/INR", "BCH/INR", "HBAR/INR",
    "AVAX/INR", "LEO/INR", "LTC/INR", "TON/INR", "SHIB/INR", "UNI/INR", "DOT/INR",
    "DAI/INR", "BGB/INR", "XMR/INR", "CRO/INR", "MNT/INR", "PEPE/INR", "AAVE/INR",
    "ENA/INR", "TAO/INR"
]

exchange = "coinswitchx"
interval_minutes = 1  # e.g. 1h candles → you can change (5, 15, 60, etc.)

# Date range
start_date = datetime(2023, 7, 1)
end_date = datetime(2025, 7, 1)

# Save folder
save_dir = "coinswitch_data"
os.makedirs(save_dir, exist_ok=True)

# --- Helper to convert datetime to epoch ms ---
def to_ms(dt: datetime) -> int:
    return int(dt.timestamp() * 1000)

# --- Main Loop ---
current = start_date
while current < end_date:
    year, month = current.year, current.month
    # Start and end of month
    start_of_month = datetime(year, month, 1)
    last_day = calendar.monthrange(year, month)[1]
    end_of_month = datetime(year, month, last_day, 23, 59, 59)

    for symbol in symbols:
        params = {
            "exchange": exchange,
            "symbol": symbol,
            "interval": interval_minutes,
            "start_time": to_ms(start_of_month),
            "end_time": to_ms(end_of_month)
        }

        url = "https://coinswitch.co/trade/api/v2/candles"
        fname = f"{symbol.replace('/','_')}_{year}-{month:02d}.json"
        fpath = os.path.join(save_dir, fname)

        if os.path.exists(fpath):
            print(f"[SKIP] {fname} already exists")
            continue

        try:
            print(f"[FETCH] {symbol} {year}-{month:02d}")
            resp = requests.get(url, params=params)
            resp.raise_for_status()
            data = resp.json()

            with open(fpath, "w") as f:
                f.write(resp.text)

            # Sleep to avoid rate-limit (adjust if needed)
            time.sleep(1)

        except Exception as e:
            print(f"[ERROR] {symbol} {year}-{month:02d}: {e}")

    # Move to next month
    if current.month == 12:
        current = current.replace(year=current.year + 1, month=1)
    else:
        current = current.replace(month=current.month + 1)


## Ye Account and API chahye hai