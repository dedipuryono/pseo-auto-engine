import json, os

MASTER = "data/auto_master.json"
LIVE = "web-app/src/data/auto_catalog.json"
BATCH = 30

with open(MASTER, "r", encoding="utf-8") as f:
    master = json.load(f)

live = []
if os.path.exists(LIVE):
    with open(LIVE, "r", encoding="utf-8") as f:
        live = json.load(f)

existing = {x["slug"] for x in live}
pending = [x for x in master if x["slug"] not in existing]
if pending:
    live.extend(pending[:BATCH])
    with open(LIVE, "w", encoding="utf-8") as f:
        json.dump(live, f, indent=2)
print(f"Live catalog: {len(live)}/{len(master)} vehicles.")