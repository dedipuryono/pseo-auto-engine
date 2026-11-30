import json

def enrich_record(r):
    make = r["make"]
    model = r["model"]
    years = r["years"]
    full = r["full_name"]
    bat = r["battery_group"]
    cca = r["cca"]
    wipers = r["wipers"]
    cab = r["cabin_filter"]
    eng = r["engine_filter"]
    adv = r["advisory"]
    adv_l = adv.lower()

    # 1. Kimia Aki & Polaritas
    if "AGM" in bat and ("Lithium" in bat or "Li-Ion" in bat):
        chem = "AGM or 16V Lithium-Ion (Check Build Date)"
    elif "AGM" in bat:
        chem = "AGM (Absorbent Glass Mat) — Required for Start-Stop / Electronics"
    else:
        chem = "Standard Flooded Lead-Acid (AGM Upgrade Recommended for Extreme Cold)"

    # 2. Lokasi Fisik Aki
    if "trunk" in adv_l or "cargo" in adv_l or "spare-tire" in adv_l:
        loc = "Rear Trunk / Cargo Floor Compartment (Vented)"
    elif "passenger seat" in adv_l or "driver seat" in adv_l or "footwell" in adv_l:
        loc = "Interior Cabin — Under Front Seat / Floorboard (Vented)"
    elif "rear passenger bench" in adv_l:
        loc = "Interior Cabin — Under Rear Passenger Seat Bench"
    elif "frunk" in adv_l or "nosecone" in adv_l:
        loc = "Front Trunk (Frunk) / Under Cowl Apron"
    elif "cowl" in adv_l:
        loc = "Engine Bay — Tucked Under Windshield Cowl Panel"
    else:
        loc = "Engine Bay — Front Driver or Passenger Side Tray"

    if "AUX14" in bat:
        loc += " + Secondary AUX14 Under Fuse Box"

    # 3. Titik Jump-Start Darurat
    if loc.startswith("Rear Trunk") or loc.startswith("Interior Cabin"):
        jump = "Use dedicated under-hood red (+) jump post and unpainted chassis ground lug; avoid jumping directly at cabin/trunk battery."
    elif "Frunk" in loc or "Tesla" in make:
        jump = "Follow EV manufacturer 12V/16V low-voltage jump-post procedure behind front tow-eye cover."
    else:
        jump = "Direct access at under-hood battery (+) terminal; attach negative (-) clamp to unpainted engine block ground."

    # 4. Status Reset BMS / OBD-II
    if make in ["BMW", "Audi", "Volkswagen", "Mercedes-Benz", "Volvo"]:
        bms = "Yes — OBD-II Battery Registration / Adaptation Required (VCDS, OBDeleven, BimmerLink, or ISTA)"
    elif make in ["Ford", "Lincoln", "Chevrolet", "GMC", "Cadillac", "Buick", "RAM", "Jeep", "Dodge", "Chrysler"] and ("BMS" in adv or "AGM" in bat):
        bms = "Recommended — Perform BMS Reset Procedure (or Allow 8-Hour Sleep Relearn)"
    else:
        bms = "No — Standard Plug-and-Play Installation (Allow 10-Minute Idle Relearn)"

    # 5. Konektor Wiper & Perkakas DIY
    if make in ["Ford", "Lincoln", "Volkswagen", "Audi", "BMW", "Mercedes-Benz", "Volvo", "Chevrolet", "GMC", "Cadillac", "Buick"] and "201" not in years[:4]:
        wiper_conn = "Pinch Tab / Top-Lock Push Button Adapter"
    elif "pinch-tab" in adv_l or "washer-nozzle" in adv_l:
        wiper_conn = "Vehicle-Specific Pinch Tab / Integrated Arm Adapter"
    else:
        wiper_conn = "Standard 9x3 / 9x4 J-Hook Arm (Universal Fit)"

    if loc.startswith("Rear Trunk") or loc.startswith("Interior Cabin"):
        diff = "Moderate (30–45 mins)"
        tools = "10mm & 13mm Socket Wrench, Torx T25/T30 Driver, Vent Tube Plug, OBD-II Reset Tool"
    elif "cowl" in adv_l or "Tesla" in make:
        diff = "Moderate (25–40 mins)"
        tools = "10mm Socket Wrench, Plastic Trim Pry Tool, Torx T20 Driver"
    else:
        diff = "Easy (15–20 mins)"
        tools = "10mm Wrench/Socket, Battery Terminal Brush, Anti-Corrosion Felt Washers"

    r["battery_chemistry"] = chem
    r["battery_location"] = loc
    r["jump_start_points"] = jump
    r["bms_reset_required"] = bms
    r["wiper_connector"] = wiper_conn
    r["diy_difficulty"] = diff
    r["tools_needed"] = tools
    r["faq_battery"] = f"The {years} {full} uses a {bat} battery rated at {cca}. {chem}."
    r["faq_location"] = f"On the {years} {full}, the battery is mounted in the {loc.lower()}. {jump}"
    r["faq_bms"] = f"BMS status for the {years} {full}: {bms}."
    r["faq_filters"] = f"The {years} {full} takes {wipers} windshield wiper blades ({wiper_conn}), cabin air filter {cab}, and engine air filter {eng}."
    return r

with open("data/auto_master.json", "r", encoding="utf-8") as f:
    master = [enrich_record(item) for item in json.load(f)]

with open("data/auto_master.json", "w", encoding="utf-8") as f:
    json.dump(master, f, indent=2)

master_map = {item["slug"]: item for item in master}
with open("web-app/src/data/auto_catalog.json", "r", encoding="utf-8") as f:
    live = json.load(f)

updated_live = [master_map.get(item["slug"], enrich_record(item)) for item in live]
with open("web-app/src/data/auto_catalog.json", "w", encoding="utf-8") as f:
    json.dump(updated_live, f, indent=2)

print(f"Enrichment selesai: {len(master)} master records & {len(updated_live)} live catalog records diperbarui.")