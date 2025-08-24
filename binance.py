import os
import subprocess
from datetime import datetime, timedelta

# --- Config ---
symbols = [
    "BTCUSDT", "ETHUSDT", "XRPUSDT", "BNBUSDT", "SOLUSDT", "TRXUSDT", "DOGEUSDT",
    "ADAUSDT", "LINKUSDT", "HYPEUSDT", "XLMUSDT", "SUIUSDT", "BCHUSDT", "HBARUSDT",
    "AVAXUSDT", "LEOUSDT", "LTCUSDT", "TONUSDT", "SHIBUSDT", "UNIUSDT", "DOTUSDT",
    "DAIUSDT", "BGBUSDT", "XMRUSDT", "CROUSDT", "MNTUSDT", "PEPEUSDT", "AAVEUSDT",
    "ENAUSDT", "TAOUSDT"
]

interval = "1m"  # timeframe from your wget example 1m, 1h, 1d

# Date range: July 2023 → July 2025
start_date = datetime(2023, 7, 1)
end_date = datetime(2025, 7, 1)

# Download folder
download_dir = "binance_data"
os.makedirs(download_dir, exist_ok=True)

# --- Generate wget commands & download ---
current = start_date
while current <= end_date:
    year = current.year
    month = f"{current.month:02d}"  # zero-padded month
    for symbol in symbols:
        filename = f"{symbol}-{interval}-{year}-{month}.zip"
        url = f"https://data.binance.us/public_data/spot/monthly/klines/{symbol}/{interval}/{filename}"
        
        # Local save path
        save_path = os.path.join(download_dir, filename)

        # Skip if already downloaded
        if os.path.exists(save_path):
            print(f"[SKIP] {filename} already exists")
            continue

        # Run wget
        cmd = ["wget", "-O", save_path, url]
        print(" ".join(cmd))
        try:
            subprocess.run(cmd, check=True)
        except subprocess.CalledProcessError:
            print(f"[ERROR] Failed to download {url}")
    
    # Move to next month
    if current.month == 12:
        current = current.replace(year=current.year + 1, month=1)
    else:
        current = current.replace(month=current.month + 1)
