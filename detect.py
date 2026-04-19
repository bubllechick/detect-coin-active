# import requests
# import gzip
# import pandas as pd
# import io
# from datetime import datetime, timedelta
# import os

# # =========================
# # CONFIG
# # =========================
# BASE_URL = "https://gz.blockchair.com/bitcoin/outputs/blockchair_bitcoin_outputs_{date}.tsv.gz"

# out_dir = "output_simple_block"
# os.makedirs(out_dir, exist_ok=True)

# output_file = os.path.join(out_dir, "hasil.txt")

# # =========================
# # INPUT
# # =========================
# start_date = input("Start date (YYYY-MM-DD): ").strip()
# end_date = input("End date (YYYY-MM-DD): ").strip()
# limit = int(input("Limit hasil: ") or 100)

# start_dt = datetime.strptime(start_date, "%Y-%m-%d")
# end_dt = datetime.strptime(end_date, "%Y-%m-%d")

# # =========================
# # LOAD FILE
# # =========================
# def load_file(date_str):
#     url = BASE_URL.format(date=date_str)

#     print("⬇️ Download:", url)

#     try:
#         r = requests.get(url, timeout=60)
#         if r.status_code != 200:
#             print(f"⚠️  No data for {date_str} (HTTP {r.status_code})")
#             return None

#         buf = io.BytesIO(r.content)
#         with gzip.GzipFile(fileobj=buf) as f:
#             df = pd.read_csv(f, sep="\t")

#         return df

#     except Exception as e:
#         print("❌ error:", e)
#         return None

# # =========================
# # PROCESS (ONLY REQUIRED FIELDS)
# # =========================
# def process(df, limit_remaining):
#     results = []

#     for _, row in df.iterrows():
#         try:
#             value = float(row.get("value", 0))
#             if value <= 0:
#                 continue

#             results.append({
#                 "block": row.get("block_id"),
#                 "address": row.get("recipient"),
#                 "btc": value / 1e8
#             })

#         except:
#             continue

#         if len(results) >= limit_remaining:
#             break

#     return results

# # =========================
# # MAIN LOOP
# # =========================
# print("\n⏳ Scanning blocks...\n")

# all_results = []
# current = start_dt

# while current <= end_dt:

#     date_str = current.strftime("%Y%m%d")

#     df = load_file(date_str)

#     if df is not None:
#         remaining = limit - len(all_results)
#         if remaining <= 0:
#             break
#         res = process(df, remaining)
#         all_results.extend(res)
#         print(f"✔ {date_str} -> {len(res)} records (total {len(all_results)})")

#     # Move to next day (handles month/year boundaries automatically)
#     current += timedelta(days=1)

#     if len(all_results) >= limit:
#         break

# # =========================
# # SAVE OUTPUT
# # =========================
# print("\n💾 Saving result...\n")

# with open(output_file, "w") as f:
#     for r in all_results[:limit]:
#         f.write(f"BLOCK {r['block']} | {r['address']} | {r['btc']:.8f} BTC\n")

# print(f"✅ DONE -> {output_file}")

# import requests
# import gzip
# import pandas as pd
# import io
# from datetime import datetime, timedelta
# import os

# # =========================
# # CONFIG
# # =========================
# BASE_URL = "https://gz.blockchair.com/bitcoin/outputs/blockchair_bitcoin_outputs_{date}.tsv.gz"

# out_dir = "output_simple_block"
# os.makedirs(out_dir, exist_ok=True)

# output_file = os.path.join(out_dir, "hasil.txt")

# # =========================
# # INPUT
# # =========================
# start_date = input("Start date (YYYY-MM-DD): ").strip()
# end_date = input("End date (YYYY-MM-DD): ").strip()
# limit = int(input("Limit hasil: ") or 100)

# print("\nMode Output:")
# print("1. Address saja")
# print("2. Full (block | address | btc)")
# mode = input("Pilih mode (1/2): ").strip()

# start_dt = datetime.strptime(start_date, "%Y-%m-%d")
# end_dt = datetime.strptime(end_date, "%Y-%m-%d")

# # =========================
# # LOAD FILE
# # =========================
# def load_file(date_str):
#     url = BASE_URL.format(date=date_str)

#     print("⬇️ Download:", url)

#     try:
#         r = requests.get(url, timeout=60)
#         if r.status_code != 200:
#             print(f"⚠️  No data for {date_str} (HTTP {r.status_code})")
#             return None

#         buf = io.BytesIO(r.content)
#         with gzip.GzipFile(fileobj=buf) as f:
#             df = pd.read_csv(f, sep="\t")

#         return df

#     except Exception as e:
#         print("❌ error:", e)
#         return None

# # =========================
# # PROCESS
# # =========================
# def process(df, limit_remaining):
#     results = []

#     for _, row in df.iterrows():
#         try:
#             value = float(row.get("value", 0))
#             if value <= 0:
#                 continue

#             results.append({
#                 "block": row.get("block_id"),
#                 "address": row.get("recipient"),
#                 "btc": value / 1e8
#             })

#         except:
#             continue

#         if len(results) >= limit_remaining:
#             break

#     return results

# # =========================
# # MAIN LOOP
# # =========================
# print("\n⏳ Scanning blocks...\n")

# all_results = []
# current = start_dt

# while current <= end_dt:

#     date_str = current.strftime("%Y%m%d")

#     df = load_file(date_str)

#     if df is not None:
#         remaining = limit - len(all_results)
#         if remaining <= 0:
#             break

#         res = process(df, remaining)
#         all_results.extend(res)

#         print(f"✔ {date_str} -> {len(res)} records (total {len(all_results)})")

#     current += timedelta(days=1)

#     if len(all_results) >= limit:
#         break

# # =========================
# # SAVE OUTPUT
# # =========================
# print("\n💾 Saving result...\n")

# with open(output_file, "w") as f:
#     for r in all_results[:limit]:
#         if mode == "1":
#             f.write(f"{r['address']}\n")
#         else:
#             f.write(f"BLOCK {r['block']} | {r['address']} | {r['btc']:.8f} BTC\n")

# print(f"✅ DONE -> {output_file}")


# import requests
# import gzip
# import pandas as pd
# import io
# from datetime import datetime, timedelta
# import os
# import sys

# # =========================
# # CONFIG
# # =========================
# BASE_URL = "https://gz.blockchair.com/bitcoin/outputs/blockchair_bitcoin_outputs_{date}.tsv.gz"

# out_dir = "output_simple_block"
# os.makedirs(out_dir, exist_ok=True)

# output_file = os.path.join(out_dir, "hasil.txt")

# # =========================
# # INPUT
# # =========================
# start_date = input("Start date (YYYY-MM-DD): ").strip()
# end_date = input("End date (YYYY-MM-DD): ").strip()
# limit = int(input("Limit hasil: ") or 100)

# print("\nMode Output:")
# print("1. Address saja")
# print("2. Full (block | address | btc)")
# mode = input("Pilih mode (1/2): ").strip()

# start_dt = datetime.strptime(start_date, "%Y-%m-%d")
# end_dt = datetime.strptime(end_date, "%Y-%m-%d")

# # =========================
# # SAVE FUNCTION
# # =========================
# def save_results(data):
#     print("\n💾 Auto-saving result...\n")
#     with open(output_file, "w") as f:
#         for r in data[:limit]:
#             if mode == "1":
#                 f.write(f"{r['address']}\n")
#             else:
#                 f.write(f"BLOCK {r['block']} | {r['address']} | {r['btc']:.8f} BTC\n")

#     print(f"✅ SAVED -> {output_file}")

# # =========================
# # LOAD FILE
# # =========================
# def load_file(date_str):
#     url = BASE_URL.format(date=date_str)
#     print("⬇️ Download:", url)

#     try:
#         r = requests.get(url, timeout=60)
#         if r.status_code != 200:
#             print(f"⚠️ No data for {date_str} (HTTP {r.status_code})")
#             return None

#         buf = io.BytesIO(r.content)
#         with gzip.GzipFile(fileobj=buf) as f:
#             df = pd.read_csv(f, sep="\t")

#         return df

#     except Exception as e:
#         print("❌ error:", e)
#         return None

# # =========================
# # PROCESS
# # =========================
# def process(df, limit_remaining):
#     results = []

#     for _, row in df.iterrows():
#         try:
#             value = float(row.get("value", 0))
#             if value <= 0:
#                 continue

#             results.append({
#                 "block": row.get("block_id"),
#                 "address": row.get("recipient"),
#                 "btc": value / 1e8
#             })

#         except:
#             continue

#         if len(results) >= limit_remaining:
#             break

#     return results

# # =========================
# # MAIN LOOP
# # =========================
# print("\n⏳ Scanning blocks...\n")

# all_results = []
# current = start_dt

# try:
#     while current <= end_dt:

#         date_str = current.strftime("%Y%m%d")

#         df = load_file(date_str)

#         if df is not None:
#             remaining = limit - len(all_results)
#             if remaining <= 0:
#                 break

#             res = process(df, remaining)
#             all_results.extend(res)

#             print(f"✔ {date_str} -> {len(res)} records (total {len(all_results)})")

#         current += timedelta(days=1)

#         if len(all_results) >= limit:
#             break

# # 🔥 HANDLE CTRL + C
# except KeyboardInterrupt:
#     print("\n\n⚠️ Dihentikan manual (CTRL+C detected)")
#     save_results(all_results)
#     sys.exit(0)

# # =========================
# # NORMAL SAVE
# # =========================
# save_results(all_results)


# import asyncio
# import aiohttp
# import gzip
# import io
# import os
# from datetime import datetime, timedelta

# # =========================
# # CONFIG
# # =========================
# BASE_URL = "https://gz.blockchair.com/bitcoin/outputs/blockchair_bitcoin_outputs_{date}.tsv.gz"

# out_dir = "output_fast_scanner"
# os.makedirs(out_dir, exist_ok=True)

# progress_file = os.path.join(out_dir, "progress.txt")

# all_results = []

# # =========================
# # SETTINGS SPEED
# # =========================
# MAX_CONCURRENT = 15  # 🔥 speed booster

# # =========================
# # PROGRESS
# # =========================
# def save_progress(date_str):
#     with open(progress_file, "w") as f:
#         f.write(date_str)

# def load_progress():
#     if os.path.exists(progress_file):
#         with open(progress_file, "r") as f:
#             return f.read().strip()
#     return None

# # =========================
# # FAST PARSER (NO PANDAS)
# # =========================
# def parse_tsv(text, limit_remaining):
#     results = []

#     lines = text.split("\n")
#     if len(lines) < 2:
#         return results

#     header = lines[0].split("\t")

#     try:
#         idx_block = header.index("block_id")
#         idx_addr = header.index("recipient")
#         idx_value = header.index("value")
#     except:
#         return results

#     for line in lines[1:]:
#         if not line:
#             continue

#         try:
#             cols = line.split("\t")
#             if len(cols) < 3:
#                 continue

#             value = float(cols[idx_value])
#             if value <= 0:
#                 continue

#             results.append({
#                 "block": cols[idx_block],
#                 "address": cols[idx_addr],
#                 "btc": value / 1e8
#             })

#         except:
#             continue

#         if len(results) >= limit_remaining:
#             break

#     return results

# # =========================
# # DOWNLOAD TASK (ASYNC)
# # =========================
# async def fetch(session, date_str):
#     url = BASE_URL.format(date=date_str)
#     print(f"⬇️ {date_str}")

#     try:
#         async with session.get(url, timeout=60) as resp:
#             if resp.status != 200:
#                 return None, date_str

#             data = await resp.read()

#             buf = io.BytesIO(data)
#             with gzip.GzipFile(fileobj=buf) as f:
#                 text = f.read().decode("utf-8")

#             return text, date_str

#     except:
#         return None, date_str

# # =========================
# # WORKER (PARALLEL)
# # =========================
# async def run_async(dates, limit):
#     global all_results

#     connector = aiohttp.TCPConnector(limit=MAX_CONCURRENT)

#     async with aiohttp.ClientSession(connector=connector) as session:

#         tasks = [fetch(session, d) for d in dates]

#         for coro in asyncio.as_completed(tasks):

#             text, date_str = await coro

#             if text:
#                 remaining = limit - len(all_results)

#                 parsed = parse_tsv(text, remaining)
#                 all_results.extend(parsed)

#                 save_progress(date_str)

#                 print(f"✔ {date_str} | total: {len(all_results)}")

#                 if len(all_results) >= limit:
#                     break

# # =========================
# # DATE GENERATOR
# # =========================
# def generate_dates(start, end):
#     current = start
#     while current <= end:
#         yield current.strftime("%Y%m%d")
#         current += timedelta(days=1)

# # =========================
# # SAVE RESULT
# # =========================
# def save_results(output_file, limit, mode):
#     print("\n💾 saving...\n")

#     with open(output_file, "w") as f:
#         for r in all_results[:limit]:
#             if mode == "1":
#                 f.write(f"{r['address']}\n")
#             else:
#                 f.write(f"{r['block']} | {r['address']} | {r['btc']:.8f} BTC\n")

#     print(f"✅ DONE -> {output_file}")

# # =========================
# # MAIN
# # =========================
# def main():

#     while True:

#         print("\n============================")
#         print("🚀 FAST SCANNER MODE (KILAT)")
#         print("============================")
#         print("1. Resume")
#         print("2. New Scan")
#         print("3. Exit")

#         choice = input("Pilih: ").strip()

#         if choice == "3":
#             break

#         limit = int(input("Limit hasil: ") or 100)

#         print("\nMode:")
#         print("1. Address")
#         print("2. Full")
#         mode = input("Pilih: ").strip()

#         global all_results
#         all_results = []

#         # =========================
#         # RESUME
#         # =========================
#         if choice == "1":
#             resume = load_progress()
#             if not resume:
#                 print("❌ No progress")
#                 continue

#             start_date = datetime.strptime(resume, "%Y%m%d")
#             end_date = input("End date (YYYY-MM-DD): ")
#             end_date = datetime.strptime(end_date, "%Y-%m-%d")

#             file_name = f"{resume}-{end_date.strftime('%Y-%m-%d')}-fast.txt"
#             output_file = os.path.join(out_dir, file_name)

#         # =========================
#         # NEW
#         # =========================
#         elif choice == "2":
#             s = input("Start (YYYY-MM-DD): ")
#             e = input("End (YYYY-MM-DD): ")

#             start_date = datetime.strptime(s, "%Y-%m-%d")
#             end_date = datetime.strptime(e, "%Y-%m-%d")

#             file_name = f"{s}-{e}-fast.txt"
#             output_file = os.path.join(out_dir, file_name)

#         else:
#             continue

#         dates = list(generate_dates(start_date, end_date))

#         print("\n⚡ SCANNING FAST...\n")

#         asyncio.run(run_async(dates, limit))

#         save_results(output_file, limit, mode)

#         print("\n✅ DONE")

# # =========================
# # RUN
# # =========================
# if __name__ == "__main__":
#     main()

# import asyncio
# import aiohttp
# import gzip
# import io
# import os
# from datetime import datetime, timedelta
# from multiprocessing import Pool, cpu_count
# from collections import defaultdict

# # =========================
# # CONFIG
# # =========================
# BASE_URL = "https://gz.blockchair.com/bitcoin/outputs/blockchair_bitcoin_outputs_{date}.tsv.gz"

# out_dir = "output_hybrid_scanner"
# os.makedirs(out_dir, exist_ok=True)

# progress_file = os.path.join(out_dir, "progress.txt")
# output_file = os.path.join(out_dir, "hasil.txt")

# MAX_CONCURRENT = 20

# # =========================
# # STATE
# # =========================
# all_results = []
# seen_addresses = set()

# # =========================
# # PROGRESS
# # =========================
# def save_progress(date_str):
#     with open(progress_file, "w") as f:
#         f.write(date_str)

# def load_progress():
#     if os.path.exists(progress_file):
#         with open(progress_file, "r") as f:
#             return f.read().strip()
#     return None

# # =========================
# # FAST MULTIPROCESS PARSER
# # =========================
# def parse_chunk(lines):
#     results = []

#     if not lines:
#         return results

#     header = lines[0].split("\t")

#     try:
#         i_block = header.index("block_id")
#         i_addr = header.index("recipient")
#         i_val = header.index("value")
#     except:
#         return results

#     for line in lines[1:]:
#         try:
#             cols = line.split("\t")
#             if len(cols) < 3:
#                 continue

#             addr = cols[i_addr]
#             if not addr:
#                 continue

#             value = float(cols[i_val])
#             if value <= 0:
#                 continue

#             results.append({
#                 "block": cols[i_block],
#                 "address": addr,
#                 "btc": value / 1e8
#             })

#         except:
#             continue

#     return results

# # =========================
# # SPLIT CHUNKS FOR CPU
# # =========================
# def chunk_data(text, workers=4):
#     lines = text.split("\n")
#     size = len(lines) // workers

#     chunks = []
#     for i in range(workers):
#         chunk = lines[i * size:(i + 1) * size]
#         if chunk:
#             chunks.append(chunk)

#     return chunks

# # =========================
# # MULTIPROCESS ENGINE
# # =========================
# def process_hybrid(text):
#     workers = cpu_count()
#     chunks = chunk_data(text, workers)

#     with Pool(workers) as pool:
#         result = pool.map(parse_chunk, chunks)

#     flat = []
#     for r in result:
#         flat.extend(r)

#     return flat

# # =========================
# # ASYNC FETCH
# # =========================
# async def fetch(session, date_str):
#     url = BASE_URL.format(date=date_str)
#     print(f"⬇️ {date_str}")

#     try:
#         async with session.get(url, timeout=60) as resp:
#             if resp.status != 200:
#                 return None, date_str

#             data = await resp.read()

#             buf = io.BytesIO(data)
#             with gzip.GzipFile(fileobj=buf) as f:
#                 text = f.read().decode("utf-8")

#             return text, date_str

#     except:
#         return None, date_str

# # =========================
# # CLUSTERING (HEURISTIC)
# # =========================
# def cluster_wallets(results):
#     clusters = defaultdict(set)

#     for r in results:
#         clusters[r["block"]].add(r["address"])

#     return clusters

# # =========================
# # RUN ENGINE
# # =========================
# async def run_engine(dates, limit):
#     global all_results, seen_addresses

#     connector = aiohttp.TCPConnector(limit=MAX_CONCURRENT)

#     async with aiohttp.ClientSession(connector=connector) as session:

#         tasks = [fetch(session, d) for d in dates]

#         for coro in asyncio.as_completed(tasks):

#             text, date_str = await coro

#             if not text:
#                 continue

#             parsed = process_hybrid(text)

#             # =========================
#             # DEDUP + LIMIT FILTER
#             # =========================
#             for r in parsed:
#                 if len(all_results) >= limit:
#                     break

#                 if r["address"] in seen_addresses:
#                     continue

#                 seen_addresses.add(r["address"])
#                 all_results.append(r)

#             save_progress(date_str)

#             print(f"✔ {date_str} | total: {len(all_results)}")

#             if len(all_results) >= limit:
#                 break

# # =========================
# # DATE GENERATOR
# # =========================
# def generate_dates(start, end):
#     current = start
#     while current <= end:
#         yield current.strftime("%Y%m%d")
#         current += timedelta(days=1)

# # =========================
# # SAVE RESULT
# # =========================
# def save_results():
#     print("\n💾 saving result...\n")

#     with open(output_file, "w") as f:
#         for r in all_results:
#             f.write(f"{r['block']} | {r['address']} | {r['btc']:.8f} BTC\n")

#     print(f"✅ DONE -> {output_file}")

# # =========================
# # MAIN MENU
# # =========================
# def main():

#     while True:

#         print("\n============================")
#         print("🚀 HYBRID BLOCKCHAIN SCANNER")
#         print("============================")
#         print("1. Resume")
#         print("2. New Scan")
#         print("3. Exit")

#         choice = input("Pilih: ").strip()

#         if choice == "3":
#             break

#         limit = int(input("Limit hasil: ") or 100)

#         global all_results, seen_addresses
#         all_results = []
#         seen_addresses = set()

#         # =========================
#         # RESUME MODE
#         # =========================
#         if choice == "1":
#             resume = load_progress()
#             if not resume:
#                 print("❌ No progress found")
#                 continue

#             start_dt = datetime.strptime(resume, "%Y%m%d")
#             end_dt = input("End date (YYYY-MM-DD): ")
#             end_dt = datetime.strptime(end_dt, "%Y-%m-%d")

#             file_name = f"{resume}-resume.txt"
#             global output_file
#             output_file = os.path.join(out_dir, file_name)

#         # =========================
#         # NEW MODE
#         # =========================
#         elif choice == "2":
#             s = input("Start (YYYY-MM-DD): ")
#             e = input("End (YYYY-MM-DD): ")

#             start_dt = datetime.strptime(s, "%Y-%m-%d")
#             end_dt = datetime.strptime(e, "%Y-%m-%d")

#             file_name = f"{s}-{e}-hybrid.txt"
#             output_file = os.path.join(out_dir, file_name)

#         else:
#             continue

#         dates = list(generate_dates(start_dt, end_dt))

#         print("\n⚡ RUNNING HYBRID ENGINE...\n")

#         asyncio.run(run_engine(dates, limit))

#         # clustering info (optional output insight)
#         clusters = cluster_wallets(all_results)
#         print(f"\n🧠 clusters detected: {len(clusters)} blocks")

#         save_results()

#         print("\n✅ FINISHED")

# # =========================
# # RUN
# # =========================
# if __name__ == "__main__":
#     main()

# import asyncio
# import aiohttp
# import gzip
# import io
# import os
# from datetime import datetime, timedelta
# from multiprocessing import Pool, cpu_count
# from collections import defaultdict

# # =========================
# # CONFIG
# # =========================
# BASE_URL = "https://gz.blockchair.com/bitcoin/outputs/blockchair_bitcoin_outputs_{date}.tsv.gz"
# MEMPOOL_API = "https://blockstream.info/api/mempool/recent"

# out_dir = "ultimate_bitcoin_engine"
# os.makedirs(out_dir, exist_ok=True)

# output_file = os.path.join(out_dir, "file.txt")

# MAX_CONCURRENT = 20

# # =========================
# # STATE
# # =========================
# utxo_set = {}
# address_balance = defaultdict(int)

# address_clusters = {}
# cluster_map = defaultdict(set)
# cluster_balance = defaultdict(int)

# cluster_id_counter = 0

# all_results = []

# # =========================
# # CLUSTER ENGINE
# # =========================
# def new_cluster():
#     global cluster_id_counter
#     cluster_id_counter += 1
#     return cluster_id_counter


# def union_cluster(addresses):
#     existing = set()

#     for a in addresses:
#         if a in address_clusters:
#             existing.add(address_clusters[a])

#     if not existing:
#         cid = new_cluster()
#     else:
#         cid = min(existing)

#     for a in addresses:
#         address_clusters[a] = cid
#         cluster_map[cid].add(a)


# # =========================
# # UTXO ENGINE
# # =========================
# def add_utxo(key, address, value):
#     utxo_set[key] = (address, value)
#     address_balance[address] += value

#     cid = address_clusters.get(address)
#     if cid:
#         cluster_balance[cid] += value


# def spend_utxo(key):
#     if key not in utxo_set:
#         return

#     addr, val = utxo_set[key]
#     address_balance[addr] -= val

#     cid = address_clusters.get(addr)
#     if cid:
#         cluster_balance[cid] -= val

#     del utxo_set[key]


# # =========================
# # MULTIPROCESS PARSER
# # =========================
# def parse_chunk(args):
#     lines, i_block, i_addr, i_val = args
#     out = []

#     for line in lines:
#         try:
#             cols = line.split("\t")
#             addr = cols[i_addr]
#             val = int(cols[i_val])

#             out.append((cols[i_block], addr, val))
#         except:
#             continue

#     return out


# def chunk_data(lines, workers):
#     size = len(lines) // workers
#     chunks = []

#     for i in range(workers):
#         start = i * size
#         end = (i + 1) * size if i < workers - 1 else len(lines)
#         chunks.append(lines[start:end])

#     return chunks


# def process_hybrid(text):
#     lines = text.split("\n")

#     header = lines[0].split("\t")
#     i_block = header.index("block_id")
#     i_addr = header.index("recipient")
#     i_val = header.index("value")

#     data_lines = lines[1:]

#     workers = cpu_count()
#     chunks = chunk_data(data_lines, workers)

#     args = [(c, i_block, i_addr, i_val) for c in chunks]

#     with Pool(workers) as pool:
#         result = pool.map(parse_chunk, args)

#     flat = []
#     for r in result:
#         flat.extend(r)

#     return flat


# # =========================
# # MEMPOOL ENGINE
# # =========================
# def process_tx(tx):
#     txid = tx.get("txid")

#     inputs = []

#     for vin in tx.get("vin", []):
#         addr = vin.get("prevout", {}).get("scriptpubkey_address")
#         if addr:
#             inputs.append(addr)

#         key = f"{vin.get('txid')}:{vin.get('vout')}"
#         spend_utxo(key)

#     for i, vout in enumerate(tx.get("vout", [])):
#         addr = vout.get("scriptpubkey_address")
#         val = vout.get("value")

#         if addr:
#             key = f"{txid}:{i}"
#             add_utxo(key, addr, val)

#     if len(inputs) > 1:
#         union_cluster(inputs)


# async def mempool_stream(session):
#     print("📡 MEMPOOL LIVE START")

#     while True:
#         try:
#             async with session.get(MEMPOOL_API) as resp:
#                 txs = await resp.json()

#                 for tx in txs:
#                     process_tx(tx)

#         except:
#             pass

#         await asyncio.sleep(5)


# # =========================
# # FETCH BLOCK DATA
# # =========================
# async def fetch(session, date_str):
#     url = BASE_URL.format(date=date_str)

#     try:
#         async with session.get(url) as resp:
#             if resp.status != 200:
#                 return None

#             data = await resp.read()

#             with gzip.GzipFile(fileobj=io.BytesIO(data)) as f:
#                 return f.read().decode()

#     except:
#         return None


# # =========================
# # ANALYTICS ENGINE
# # =========================
# def analyze(addr, block=""):
#     bal = address_balance.get(addr, 0)
#     cid = address_clusters.get(addr)

#     cluster_size = len(cluster_map[cid]) if cid else 1

#     return {
#         "address": addr,
#         "balance": bal / 1e8,
#         "block": block,
#         "cluster": cid,
#         "cluster_size": cluster_size
#     }


# # =========================
# # ENGINE RUNNER
# # =========================
# async def run_engine(dates):
#     connector = aiohttp.TCPConnector(limit=MAX_CONCURRENT)

#     async with aiohttp.ClientSession(connector=connector) as session:

#         asyncio.create_task(mempool_stream(session))

#         tasks = [fetch(session, d) for d in dates]

#         for coro in asyncio.as_completed(tasks):

#             text = await coro
#             if not text:
#                 continue

#             parsed = process_hybrid(text)

#             for block, addr, val in parsed:

#                 key = f"{block}:{addr}"
#                 add_utxo(key, addr, val)
#                 union_cluster([addr])

#                 all_results.append(analyze(addr, block))


# # =========================
# # SAVE ALL OUTPUT (NO TOP LIMIT)
# # =========================
# def save_file():
#     print("\n💾 saving all addresses...")

#     with open(output_file, "w") as f:
#         for r in all_results:

#             f.write(
#                 f"{r['address']} | "
#                 f"{r['balance']:.8f} BTC | "
#                 f"block={r['block']} | "
#                 f"cluster={r['cluster']} | "
#                 f"size={r['cluster_size']}\n"
#             )

#     print("✅ saved -> file.txt")


# # =========================
# # DATE GEN
# # =========================
# def generate_dates(start, end):
#     while start <= end:
#         yield start.strftime("%Y%m%d")
#         start += timedelta(days=1)


# # =========================
# # MAIN
# # =========================
# def main():

#     s = input("Start YYYY-MM-DD: ")
#     e = input("End YYYY-MM-DD: ")

#     start = datetime.strptime(s, "%Y-%m-%d")
#     end = datetime.strptime(e, "%Y-%m-%d")

#     dates = list(generate_dates(start, end))

#     asyncio.run(run_engine(dates))

#     save_file()


# if __name__ == "__main__":
#     main()


import asyncio
import aiohttp
import gzip
import io
import os
from datetime import datetime, timedelta
from collections import defaultdict

# =========================
# CONFIG
# =========================
BASE_URL = "https://gz.blockchair.com/bitcoin/outputs/blockchair_bitcoin_outputs_{date}.tsv.gz"
MEMPOOL_API = "https://blockstream.info/api/mempool/recent"

out_dir = "btc_engine_fast"
os.makedirs(out_dir, exist_ok=True)

output_file = os.path.join(out_dir, "file.txt")

# =========================
# STATE (UTXO + GRAPH)
# =========================
utxo = {}  # txid:vout -> (addr, value)
balance = defaultdict(int)

address_cluster = {}
cluster_map = defaultdict(set)
cluster_balance = defaultdict(int)

cluster_id = 0

all_rows = []

# =========================
# CLUSTER ENGINE
# =========================
def new_cluster():
    global cluster_id
    cluster_id += 1
    return cluster_id


def join_cluster(addresses):
    existing = set()

    for a in addresses:
        if a in address_cluster:
            existing.add(address_cluster[a])

    if not existing:
        cid = new_cluster()
    else:
        cid = min(existing)

    for a in addresses:
        address_cluster[a] = cid
        cluster_map[cid].add(a)


# =========================
# UTXO ENGINE
# =========================
def add_utxo(key, addr, val):
    utxo[key] = (addr, val)
    balance[addr] += val

    cid = address_cluster.get(addr)
    if cid:
        cluster_balance[cid] += val


def spend_utxo(key):
    if key not in utxo:
        return

    addr, val = utxo[key]
    balance[addr] -= val

    cid = address_cluster.get(addr)
    if cid:
        cluster_balance[cid] -= val

    del utxo[key]


# =========================
# PARSER (FAST SINGLE THREAD)
# =========================
def parse(text):
    lines = text.split("\n")

    header = lines[0].split("\t")

    i_block = header.index("block_id")
    i_addr = header.index("recipient")
    i_val = header.index("value")

    for line in lines[1:]:
        try:
            cols = line.split("\t")

            block = cols[i_block]
            addr = cols[i_addr]
            val = int(cols[i_val])

            yield block, addr, val

        except:
            continue


# =========================
# FETCH BLOCK DATA
# =========================
async def fetch(session, date):
    url = BASE_URL.format(date=date)

    try:
        async with session.get(url, timeout=60) as r:
            if r.status != 200:
                return None

            data = await r.read()

            with gzip.GzipFile(fileobj=io.BytesIO(data)) as f:
                return f.read().decode()

    except:
        return None


# =========================
# MEMPOOL (LIMITED SAFE STREAM)
# =========================
async def mempool_worker(session):
    while True:
        try:
            async with session.get(MEMPOOL_API) as r:
                txs = await r.json()

                for tx in txs:
                    process_mempool(tx)

        except:
            pass

        await asyncio.sleep(10)


def process_mempool(tx):
    txid = tx.get("txid")

    inputs = []

    for vin in tx.get("vin", []):
        addr = vin.get("prevout", {}).get("scriptpubkey_address")
        if addr:
            inputs.append(addr)

        key = f"{vin.get('txid')}:{vin.get('vout')}"
        spend_utxo(key)

    for i, vout in enumerate(tx.get("vout", [])):
        addr = vout.get("scriptpubkey_address")
        val = vout.get("value")

        if addr:
            key = f"{txid}:{i}"
            add_utxo(key, addr, val)

    if len(inputs) > 1:
        join_cluster(inputs)


# =========================
# ANALYTICS
# =========================
def analyze(addr, block):
    bal = balance.get(addr, 0)
    cid = address_cluster.get(addr)

    return {
        "address": addr,
        "balance": bal / 1e8,
        "block": block,
        "cluster": cid,
        "cluster_size": len(cluster_map[cid]) if cid else 1
    }


# =========================
# ENGINE
# =========================
async def run(dates):
    connector = aiohttp.TCPConnector(limit=10)

    async with aiohttp.ClientSession(connector=connector) as session:

        # start mempool AFTER scan stabil (no lag)
        asyncio.create_task(mempool_worker(session))

        for d in dates:
            text = await fetch(session, d)

            if not text:
                continue

            for block, addr, val in parse(text):

                key = f"{block}:{addr}"

                add_utxo(key, addr, val)
                join_cluster([addr])

                all_rows.append(analyze(addr, block))

            print(f"✔ {d} | rows: {len(all_rows)} | utxo: {len(utxo)}")


# =========================
# SAVE OUTPUT
# =========================
def save():
    print("\n💾 saving file...")

    with open(output_file, "w") as f:
        for r in all_rows:
            f.write(
                f"{r['address']} | "
                f"{r['balance']:.8f} BTC | "
                f"{r['block']} | "
                f"cluster={r['cluster']} | "
                f"size={r['cluster_size']}\n"
            )

    print("✅ DONE -> file.txt")


# =========================
# DATE GENERATOR
# =========================
def gen_dates(start, end):
    while start <= end:
        yield start.strftime("%Y%m%d")
        start += timedelta(days=1)


# =========================
# MAIN
# =========================
def main():
    s = input("Start YYYY-MM-DD: ")
    e = input("End YYYY-MM-DD: ")

    start = datetime.strptime(s, "%Y-%m-%d")
    end = datetime.strptime(e, "%Y-%m-%d")

    dates = list(gen_dates(start, end))

    asyncio.run(run(dates))
    save()


if __name__ == "__main__":
    main()