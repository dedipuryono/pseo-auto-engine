
import json, re

EXTRA_3 = [
    ("Subaru", "Outback", "2015-2019", "BCI Group 25 / Group 35", "640 CCA", "26 in Driver / 17 in Passenger / 14 in Rear", "CF10285", "CA9997", "3.6R 6-cylinder trims use Group 35 while 2.5i trims use Group 25; both fit with standard J-hooks."),
    ("Subaru", "Forester", "2014-2018", "BCI Group 35", "640 CCA", "26 in Driver / 17 in Passenger / 14 in Rear", "CF10930", "CA9997", "4th-gen Forester uses top-post Group 35; upgrading to 650+ CCA AGM improves sub-zero cranking."),
    ("Subaru", "Forester", "2025-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 17 in Passenger / 14 in Rear", "CF12436", "CA12295", "6th-gen Forester upgraded to Group 48 (H6) AGM for stronger Start-Stop durability."),
    ("Subaru", "Crosstrek", "2024-2026", "BCI Group 47 (H5) / Group 48 (H6) AGM", "650 - 760 CCA", "26 in Driver / 16 in Passenger / 12 in Rear", "CF12436", "CA12295", "3rd-gen Crosstrek moved to European DIN H5/H6 AGM batteries."),
    ("Subaru", "Ascent", "2019-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 20 in Passenger / 14 in Rear", "CF12436", "CA12295", "3-row turbo SUV requires high-reserve Group 48 (H6) AGM."),
    ("Subaru", "Impreza", "2017-2023", "BCI Group 35", "640 CCA", "26 in Driver / 16 in Passenger / 12 in Rear", "CF12436", "CA12295", "5th-gen Impreza shares battery, wiper, and air filter sizes with the 2018-2023 Crosstrek."),
    ("Subaru", "WRX", "2015-2021", "BCI Group 35", "640 CCA", "26 in Driver / 16 in Passenger", "CF10930", "CA9997", "VA-chassis WRX uses standard Group 35 top-post fitment."),
    ("Subaru", "WRX", "2022-2026", "BCI Group 47 (H5) / Group 48 (H6)", "650 - 760 CCA", "26 in Driver / 16 in Passenger", "CF12436", "CA12295", "VB-chassis 2.4L Turbo WRX uses DIN H5/H6 battery trays."),
    ("Subaru", "Legacy", "2020-2025", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 18 in Passenger", "CF12436", "CA12295", "Shares mechanical and electrical components with the 2020-2025 Subaru Outback."),
    ("Nissan", "Rogue", "2014-2020", "BCI Group 35", "640 CCA", "26 in Driver / 17 in Passenger / 12 in Rear", "CF11854", "CA11858", "2nd-gen Rogue uses standard Group 35; cabin filter sits vertically behind the lower center console."),
    ("Nissan", "Sentra", "2020-2026", "BCI Group 47 (H5)", "570 - 650 CCA", "26 in Driver / 16 in Passenger", "CF12554", "CA12552", "8th-gen Sentra switched from Group 51R to European Group 47 (H5)."),
    ("Nissan", "Sentra", "2013-2019", "BCI Group 51R / Group 35", "500 - 640 CCA", "28 in Driver / 14 in Passenger", "CF11177", "CA11112", "Check existing battery tray width before ordering—some trims fit Group 35 while others fit 51R."),
    ("Nissan", "Altima", "2013-2018", "BCI Group 35 (4-Cyl) / Group 24F (V6)", "640 - 700 CCA", "28 in Driver / 16 in Passenger", "CF11173", "CA11450", "5th-gen Altima uses Group 35 on 2.5L models and Group 24F on 3.5L V6 trims."),
    ("Nissan", "Pathfinder", "2022-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 18 in Passenger / 12 in Rear", "CF12554", "CA12937", "5th-gen 9-speed Pathfinder requires Group 48 (H6) AGM for Auto Start-Stop."),
    ("Nissan", "Pathfinder", "2013-2020", "BCI Group 35", "640 CCA", "26 in Driver / 16 in Passenger / 12 in Rear", "CF11776", "CA11177", "3.5L V6 4th-gen Pathfinder uses top-post Group 35 with 640+ CCA."),
    ("Nissan", "Frontier", "2022-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24 in Driver / 17 in Passenger", "CF12554", "CA12938", "3rd-gen 3.8L V6 Frontier uses Group 48 (H6) AGM."),
    ("Nissan", "Frontier", "2005-2021", "BCI Group 24F / Group 35", "640 - 700 CCA", "24 in Driver / 18 in Passenger", "CF10553 (2-Pack)", "CA4309", "2nd-gen Frontier uses a two-piece stacked cabin air filter behind the glovebox."),
    ("Nissan", "Murano", "2015-2024", "BCI Group 35", "640 CCA", "26 in Driver / 18 in Passenger / 12 in Rear", "CF11776", "CA11177", "3.5L V6 Murano uses Group 35 with standard J-hook wiper arms."),
    ("Nissan", "Kicks", "2018-2024", "BCI Group 47 (H5)", "550 - 600 CCA", "26 in Driver / 16 in Passenger / 12 in Rear", "CF12554", "CA12296", "Compact crossover uses Group 47 (H5) with 600 CCA cold-cranking capacity."),
    ("Hyundai", "Tucson", "2016-2021", "BCI Group 47 (H5) / Group 48 (H6)", "600 - 760 CCA", "26 in Driver / 16 in Passenger / 14 in Rear", "CF12160", "CA12065", "3rd-gen Tucson uses European DIN H5/H6 batteries and standard J-hook wipers."),
    ("Hyundai", "Santa Fe", "2019-2023", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 16 in Passenger / 12 in Rear", "CF11966", "CA11943", "4th-gen Santa Fe requires Group 48 (H6) AGM to support Auto Start-Stop."),
    ("Hyundai", "Santa Fe", "2024-2026", "BCI Group 48 (H6) / Group 94R (H7) AGM", "760 - 800 CCA", "26 in Driver / 18 in Passenger / 12 in Rear", "CF12820", "CA13160", "5th-gen boxy Santa Fe uses H6/H7 AGM batteries (Hybrid houses 12V inside the rear lithium pack)."),
    ("Hyundai", "Palisade", "2020-2026", "BCI Group 49 (H8) AGM", "850 - 900 CCA AGM", "26 in Driver / 20 in Passenger / 12 in Rear", "CF12820", "CA11943", "Flagship 3.8L V6 SUV requires a large Group 49 (H8) 900 CCA AGM battery."),
    ("Hyundai", "Sonata", "2020-2026", "BCI Group 47 (H5) / Group 48 (H6) AGM", "650 - 760 CCA", "26 in Driver / 18 in Passenger", "CF12820", "CA12946", "8th-gen Sonata uses DIN H5/H6 batteries (Hybrid trims use a trunk-mounted 12V module)."),
    ("Hyundai", "Kona", "2018-2023", "BCI Group 47 (H5)", "570 - 650 CCA", "26 in Driver / 16 in Passenger / 12 in Rear", "CF12160", "CA12297", "1st-gen gas Kona uses Group 47 (H5) with J-hook wiper arms."),
    ("Hyundai", "Kona", "2024-2026", "BCI Group 47 (H5) / Group 48 (H6) AGM", "650 - 760 CCA", "26 in Driver / 16 in Passenger / 12 in Rear", "CF12820", "CA13161", "2nd-gen Kona requires AGM chemistry on Start-Stop equipped trims."),
    ("Hyundai", "IONIQ 5", "2022-2026", "BCI Group 47 (H5) 12V AGM", "600 CCA AGM", "26 in Driver / 18 in Passenger", "CF12820", "All-Electric EV (No Engine Filter)", "Upgrading the factory flooded 12V battery to a Group 47 (H5) AGM prevents ICCU low-voltage drain issues."),
    ("Kia", "Sportage", "2017-2022", "BCI Group 47 (H5) / Group 48 (H6)", "600 - 760 CCA", "26 in Driver / 16 in Passenger / 12 in Rear", "CF12160", "CA12065", "Shares mechanical and filter specs with the 2016-2021 Hyundai Tucson."),
    ("Kia", "Sorento", "2021-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 16 in Passenger / 12 in Rear", "CF12820", "CA12947", "4th-gen Sorento uses Group 48 (H6) AGM across 2.5L and 2.5T trims."),
    ("Kia", "Forte", "2019-2024", "BCI Group 47 (H5)", "570 - 650 CCA", "24 in Driver / 16 in Passenger", "CF12820", "CA12064", "3rd-gen Forte uses Group 47 (H5) and standard J-hook wipers."),
    ("Kia", "K5", "2021-2026", "BCI Group 47 (H5) / Group 48 (H6) AGM", "650 - 760 CCA", "26 in Driver / 18 in Passenger", "CF12820", "CA12946", "Shares platform with the 8th-gen Hyundai Sonata."),
    ("Kia", "Soul", "2020-2025", "BCI Group 47 (H5)", "570 - 650 CCA", "24 in Driver / 20 in Passenger / 11 in Rear", "CF12820", "CA12064", "3rd-gen Soul uses Group 47 (H5) with AGM required on Idle Stop and Go trims."),
    ("Kia", "Carnival", "2022-2026", "BCI Group 49 (H8) AGM", "850 - 900 CCA AGM", "26 in Driver / 20 in Passenger / 14 in Rear", "CF12820", "CA11943", "3.5L V6 MPV uses the heavy-duty Group 49 (H8) 900 CCA AGM battery."),
    ("Mazda", "CX-5", "2013-2016", "BCI Group 35", "640 CCA", "24 in Driver / 18 in Passenger / 14 in Rear", "CF11811", "CA11259", "1st-gen CX-5 uses top-post Group 35 and J-hook wiper arms."),
    ("Mazda", "CX-50", "2023-2026", "BCI Group 47 (H5) / Group 35", "640 - 650 CCA", "24 in Driver / 18 in Passenger / 12 in Rear", "CF11811", "CA12970", "Turbo trims require AGM chemistry for i-Stop system reliability."),
    ("Mazda", "CX-9", "2016-2023", "BCI Group 35 / Group 48 (H6)", "640 - 760 CCA", "24 in Driver / 18 in Passenger / 14 in Rear", "CF11811", "CA12167", "2.5L Turbo 3-row SUV benefits from upgrading to 760 CCA AGM in cold climates."),
    ("Mazda", "CX-90", "2024-2026", "BCI Group 48 (H6) / Group 94R (H7) AGM", "760 - 800 CCA", "26 in Driver / 18 in Passenger / 12 in Rear", "CF13170", "CA13171", "Inline-6 mild-hybrid SUV uses a 12V H6/H7 AGM battery under the front cowl."),
    ("Mazda", "Mazda3", "2019-2026", "BCI Group 35 / Group 47 (H5)", "600 - 640 CCA", "26 in Driver / 16 in Passenger", "CF12773", "CA12774", "4th-gen Mazda3 uses integrated washer-nozzle wiper arms—verify adapter compatibility."),
    ("Mazda", "CX-30", "2020-2026", "BCI Group 35 / Group 47 (H5)", "600 - 640 CCA", "26 in Driver / 16 in Passenger / 14 in Rear", "CF12773", "CA12774", "Shares mechanical, battery, and filter specifications with the 4th-gen Mazda3."),
    ("Mitsubishi", "Outlander", "2022-2026", "BCI Group 47 (H5) AGM", "600 CCA AGM", "26 in Driver / 17 in Passenger / 12 in Rear", "CF12554", "CA12936", "4th-gen Outlander shares platform and maintenance parts with the 2021+ Nissan Rogue.")
]

with open("data/auto_master.json", "r", encoding="utf-8") as f:
    records = json.load(f)

seen = {r["slug"] for r in records}
for make, model, years, bat_grp, cca, wipers, cab_f, eng_f, adv in EXTRA_3:
    slug = re.sub(r"[^a-z0-9]+", "-", f"{years}-{make}-{model}-battery-wiper-filter-size".lower()).strip("-")
    if slug in seen: continue
    seen.add(slug)
    clean_bat = bat_grp.split("/")[0].strip()
    records.append({"slug": slug, "make": make, "model": model, "full_name": f"{make} {model}", "years": years, "battery_group": bat_grp, "cca": cca, "wipers": wipers, "cabin_filter": cab_f, "engine_filter": eng_f, "advisory": adv, "battery_query": f"{clean_bat} car battery {years} {make} {model}"})

with open("data/auto_master.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
print(f"Potongan 3 selesai. Total stok: {len(records)} kendaraan.")
