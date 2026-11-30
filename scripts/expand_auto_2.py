
import json, re

EXTRA_2 = [
    ("Toyota", "Camry", "2012-2017", "BCI Group 24F / Group 35", "640 - 700 CCA", "26 in Driver / 18 in Passenger", "CF10285", "CA10171 (4-Cyl) / CA10169 (V6)", "4-cylinder and V6 engines use different air filter housings; confirm engine size before ordering."),
    ("Toyota", "Camry", "2025-2026", "BCI Group 47 (H5) / LN1 AGM", "570 - 650 CCA", "26 in Driver / 20 in Passenger", "CF12157", "CA12289", "All-hybrid 9th-gen Camry uses a vented 12V AGM battery in the trunk side well."),
    ("Toyota", "Corolla", "2014-2019", "BCI Group 35", "640 CCA", "26 in Driver / 16 in Passenger", "CF10285", "CA10190", "11th-gen Corolla uses standard top-post Group 35 with 640+ CCA for reliable winter starts."),
    ("Toyota", "Corolla Cross", "2022-2026", "BCI Group 140R (H4) / Group 47 (H5)", "550 - 600 CCA", "26 in Driver / 16 in Passenger / 12 in Rear", "CF12157", "CA12377", "Hybrid trims house the 12V auxiliary battery in the rear cargo quarter panel."),
    ("Toyota", "Prius", "2010-2015", "JIS S46B24R Pencil-Post AGM", "325 - 410 CCA AGM", "26 in Driver / 16 in Passenger / 16 in Rear", "CF10285", "CA10741", "3rd-gen Prius strictly requires a JIS pencil-post S46B24R vented AGM battery in the rear trunk."),
    ("Toyota", "Prius", "2016-2022", "BCI Group 140R (H4)", "470 - 550 CCA", "28 in Driver / 16 in Passenger", "CF12157", "CA12065", "4th-gen Prius moved the 12V battery back under the hood using a standard Group 140R (H4) footprint."),
    ("Toyota", "Prius", "2023-2026", "BCI Group 140R (H4) AGM", "500 CCA AGM", "28 in Driver / 16 in Passenger", "CF12157", "CA12289", "5th-gen Prius mounts a vented Group 140R AGM battery in the rear cargo floor."),
    ("Toyota", "Sienna", "2011-2020", "BCI Group 24F", "700 - 750 CCA", "28 in Driver / 20 in Passenger / 16 in Rear", "CF10285", "CA10755", "3.5L V6 minivan uses high-reserve Group 24F; verify positive terminal is on the right side."),
    ("Toyota", "Sienna", "2021-2026", "BCI Group 47 (H5) AGM", "600 CCA AGM", "28 in Driver / 18 in Passenger / 14 in Rear", "CF12157", "CA12289", "4th-gen Hybrid Sienna houses its 12V AGM battery in the left rear cargo compartment."),
    ("Toyota", "Highlander", "2014-2019", "BCI Group 24F", "700 - 750 CCA", "26 in Driver / 20 in Passenger / 12 in Rear", "CF10285", "CA10755", "Gas V6 models use under-hood Group 24F; Hybrid models use rear-mounted S55D23R AGM."),
    ("Toyota", "Tacoma", "2005-2015", "BCI Group 24F (Group 27F w/ Tow Pkg)", "700 - 750 CCA", "22 in Driver / 21 in Passenger", "CF10374", "CA9683 (V6) / CA10163 (4-Cyl)", "Trucks equipped with the factory Tow Package have a larger tray built for Group 27F batteries."),
    ("Toyota", "Tacoma", "2024-2026", "BCI Group 48 (H6) / Group 94R (H7) AGM", "760 - 800 CCA", "22 in Driver / 20 in Passenger", "CF12157", "CA13120", "4th-gen TNGA-F Tacoma switched from Group 24F to European H6/H7 AGM footprints."),
    ("Toyota", "Tundra", "2007-2021", "BCI Group 27F", "750 - 810 CCA", "26 in Driver / 22 in Passenger", "CF10285", "CA10343", "5.7L V8 Tundra requires a high-output Group 27F battery with reverse-terminal layout."),
    ("Toyota", "Tundra", "2022-2026", "BCI Group 94R (H7) AGM", "800 CCA AGM", "24 in Driver / 24 in Passenger", "CF12157", "CA12950", "Twin-turbo V6 Tundra mounts a Group 94R (H7) AGM battery under the hood (rear seat on i-FORCE MAX)."),
    ("Toyota", "4Runner", "2025-2026", "BCI Group 48 (H6) / Group 94R (H7) AGM", "760 - 800 CCA", "24 in Driver / 20 in Passenger / 12 in Rear", "CF12157", "CA13120", "6th-gen 4Runner uses modern H6/H7 AGM batteries to power turbo-hybrid chassis systems."),
    ("Toyota", "Venza", "2021-2024", "BCI Group 47 (H5) AGM", "600 CCA AGM", "26 in Driver / 16 in Passenger / 12 in Rear", "CF12157", "CA12289", "All-hybrid Venza mounts a vented Group 47 AGM battery in the right rear trunk corner."),
    ("Toyota", "Sequoia", "2008-2022", "BCI Group 27F", "750 - 810 CCA", "26 in Driver / 22 in Passenger / 14 in Rear", "CF10285", "CA10343", "Shares mechanical and electrical platform with the 2007-2021 Tundra."),
    ("Toyota", "Avalon", "2019-2022", "BCI Group 47 (H5) / Group 48 (H6)", "650 - 760 CCA", "26 in Driver / 20 in Passenger", "CF12157", "CA12377", "TNGA-K platform uses European DIN H5/H6 batteries."),
    ("Lexus", "RX 350", "2016-2022", "BCI Group 24F", "700 - 750 CCA", "26 in Driver / 22 in Passenger / 14 in Rear", "CF12157", "CA10755", "4th-gen RX 350 uses standard Group 24F top-post with 700+ CCA."),
    ("Lexus", "RX 350", "2023-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 20 in Passenger / 12 in Rear", "CF12157", "CA12377", "5th-gen RX uses Group 48 (H6) AGM for Auto Start-Stop durability."),
    ("Lexus", "ES 350", "2019-2026", "BCI Group 47 (H5) / Group 48 (H6)", "650 - 760 CCA", "26 in Driver / 20 in Passenger", "CF12157", "CA12377", "3.5L V6 sedan accepts Group 47 (H5) or higher-capacity Group 48 (H6)."),
    ("Lexus", "NX 350", "2022-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 16 in Passenger / 12 in Rear", "CF12157", "CA12377", "2nd-gen NX requires AGM chemistry for Start-Stop and digital latch systems."),
    ("Honda", "CR-V", "2012-2016", "BCI Group 51R", "500 CCA", "26 in Driver / 16 in Passenger / 13 in Rear", "CF10134", "CA11258", "4th-gen CR-V uses Group 51R; upgrade to a 500+ CCA AGM unit for cold northern climates."),
    ("Honda", "Civic", "2012-2015", "BCI Group 51R", "500 CCA", "26 in Driver / 22 in Passenger", "CF10134", "CA11113", "9th-gen Civic uses opposing twin wiper blades (26 in / 22 in) and Group 51R battery."),
    ("Honda", "Accord", "2013-2017", "BCI Group 51R (4-Cyl) / Group 24F (V6)", "500 - 700 CCA", "26 in Driver / 19 in Passenger", "CF10134", "CA11476 (4-Cyl) / CA11477 (V6)", "2.4L 4-cylinder models use Group 51R while 3.5L V6 models use larger Group 24F."),
    ("Honda", "Accord", "2023-2026", "BCI Group 47 (H5) / Group 140R (Hybrid)", "550 - 650 CCA", "24 in Driver / 19 in Passenger", "CF11182", "CA13128 (1.5T) / CA13129 (Hybrid)", "11th-gen Accord upgraded to European H5/H4 battery sizes for stronger cold cranking."),
    ("Honda", "Pilot", "2023-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 22 in Passenger / 12 in Rear", "CF11182", "CA13130", "4th-gen Pilot V6 uses Group 48 (H6) AGM across all trims."),
    ("Honda", "Odyssey", "2011-2017", "BCI Group 24F", "700 - 750 CCA", "26 in Driver / 22 in Passenger / 16 in Rear", "CF10134", "CA11042", "Power sliding doors and rear entertainment benefit from 725+ CCA Group 24F batteries."),
    ("Honda", "Odyssey", "2018-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "28 in Driver / 24 in Passenger / 14 in Rear", "CF11182", "CA12061", "5th-gen Odyssey requires Group 48 (H6) AGM to support Auto Idle Stop."),
    ("Honda", "HR-V", "2016-2022", "BCI Group 51R", "500 CCA", "26 in Driver / 18 in Passenger / 10 in Rear", "CF11182", "CA12052", "1st-gen HR-V uses compact Group 51R; carry a portable lithium jump starter in sub-zero regions."),
    ("Honda", "HR-V", "2023-2026", "BCI Group 47 (H5)", "550 - 650 CCA", "24 in Driver / 19 in Passenger / 12 in Rear", "CF11182", "CA12051", "2nd-gen HR-V shares mechanical platform with the 11th-gen Civic and uses Group 47 (H5)."),
    ("Honda", "Ridgeline", "2017-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 24 in Passenger", "CF10134", "CA12061", "2nd-gen Ridgeline requires Group 48 (H6) AGM for Start-Stop and in-bed audio accessories."),
    ("Honda", "Ridgeline", "2006-2014", "BCI Group 24F", "700 CCA", "22 in Driver / 22 in Passenger", "CF10134", "CA10013", "1st-gen Ridgeline uses top-post Group 24F and symmetric 22-inch wiper blades."),
    ("Honda", "Passport", "2019-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 24 in Passenger / 14 in Rear", "CF10134", "CA12061", "Shares battery, wiper, and air filter components with the 3rd-gen Honda Pilot."),
    ("Honda", "Fit", "2015-2020", "BCI Group 151R", "340 - 410 CCA", "28 in Driver / 14 in Passenger / 14 in Rear", "CF11182", "CA11949", "Ultra-compact Group 151R battery; check terminal tightness carefully on replacement."),
    ("Acura", "MDX", "2014-2020", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 20 in Passenger / 12 in Rear", "CF10134", "CA11477", "Idle Stop trims strictly require Group 48 (H6) AGM."),
    ("Acura", "MDX", "2022-2026", "BCI Group 48 (H6) / Group 94R (H7) AGM", "760 - 800 CCA", "26 in Driver / 20 in Passenger / 12 in Rear", "CF11182", "CA12960", "4th-gen MDX Type S models use the larger Group 94R (H7) AGM battery."),
    ("Acura", "RDX", "2019-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 16 in Passenger / 14 in Rear", "CF11182", "CA12630", "2.0L Turbo RDX requires Group 48 (H6) AGM to prevent Idle Stop system warnings."),
    ("Acura", "TLX", "2015-2020", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 18 in Passenger", "CF10134", "CA11476", "Uses European H6 AGM footprint across 2.4L and 3.5L trims."),
    ("Acura", "Integra", "2023-2026", "BCI Group 47 (H5) AGM", "650 CCA AGM", "24 in Driver / 19 in Passenger", "CF11182", "CA13128", "1.5L Turbo Integra uses Group 47 (H5) AGM with Auto Start-Stop.")
]

with open("data/auto_master.json", "r", encoding="utf-8") as f:
    records = json.load(f)

seen = {r["slug"] for r in records}
for make, model, years, bat_grp, cca, wipers, cab_f, eng_f, adv in EXTRA_2:
    slug = re.sub(r"[^a-z0-9]+", "-", f"{years}-{make}-{model}-battery-wiper-filter-size".lower()).strip("-")
    if slug in seen: continue
    seen.add(slug)
    clean_bat = bat_grp.split("/")[0].strip()
    records.append({"slug": slug, "make": make, "model": model, "full_name": f"{make} {model}", "years": years, "battery_group": bat_grp, "cca": cca, "wipers": wipers, "cabin_filter": cab_f, "engine_filter": eng_f, "advisory": adv, "battery_query": f"{clean_bat} car battery {years} {make} {model}"})

with open("data/auto_master.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
print(f"Potongan 2 selesai. Total stok: {len(records)} kendaraan.")
