import requests
import gzip
import pandas as pd
import io
from datetime import datetime, timedelta
import os

# =========================
# CONFIG
# =========================
BASE_URL = "https://gz.blockchair.com/bitcoin/outputs/blockchair_bitcoin_outputs_{date}.tsv.gz"

out_dir = "output_simple_block"
os.makedirs(out_dir, exist_ok=True)

output_file = os.path.join(out_dir, "hasil.txt")

# =========================
# INPUT
# =========================
start_date = input("Start date (YYYY-MM-DD): ").strip()
end_date = input("End date (YYYY-MM-DD): ").strip()
limit = int(input("Limit hasil: ") or 100)

start_dt = datetime.strptime(start_date, "%Y-%m-%d")
end_dt = datetime.strptime(end_date, "%Y-%m-%d")

# =========================
# LOAD FILE
# =========================
def load_file(date_str):
    url = BASE_URL.format(date=date_str)

    print("⬇️ Download:", url)

    try:
        r = requests.get(url, timeout=60)
        if r.status_code != 200:
            print(f"⚠️  No data for {date_str} (HTTP {r.status_code})")
            return None

        buf = io.BytesIO(r.content)
        with gzip.GzipFile(fileobj=buf) as f:
            df = pd.read_csv(f, sep="\t")

        return df

    except Exception as e:
        print("❌ error:", e)
        return None

# =========================
# PROCESS (ONLY REQUIRED FIELDS)
# =========================
def process(df, limit_remaining):
    results = []

    for _, row in df.iterrows():
        try:
            value = float(row.get("value", 0))
            if value <= 0:
                continue

            results.append({
                "block": row.get("block_id"),
                "address": row.get("recipient"),
                "btc": value / 1e8
            })

        except:
            continue

        if len(results) >= limit_remaining:
            break

    return results

# =========================
# MAIN LOOP
# =========================
print("\n⏳ Scanning blocks...\n")

all_results = []
current = start_dt

while current <= end_dt:

    date_str = current.strftime("%Y%m%d")

    df = load_file(date_str)

    if df is not None:
        remaining = limit - len(all_results)
        if remaining <= 0:
            break
        res = process(df, remaining)
        all_results.extend(res)
        print(f"✔ {date_str} -> {len(res)} records (total {len(all_results)})")

    # Move to next day (handles month/year boundaries automatically)
    current += timedelta(days=1)

    if len(all_results) >= limit:
        break

# =========================
# SAVE OUTPUT
# =========================
print("\n💾 Saving result...\n")

with open(output_file, "w") as f:
    for r in all_results[:limit]:
        f.write(f"BLOCK {r['block']} | {r['address']} | {r['btc']:.8f} BTC\n")

print(f"✅ DONE -> {output_file}")
