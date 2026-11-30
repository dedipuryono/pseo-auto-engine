
import json, re

EXTRA_1 = [
    ("Ford", "F-150", "2009-2014", "BCI Group 65", "850 CCA", "22 in Driver / 22 in Passenger", "No Factory Cabin Filter", "FA1883 / CA10262", "Classic 12th-gen F-150 uses a top-post Group 65 battery; choose 850 CCA for cold northern winters."),
    ("Ford", "F-250 Super Duty", "2017-2026", "BCI Group 65 (Dual on 6.7L Power Stroke)", "850 CCA", "22 in Driver / 22 in Passenger", "CF12150 / FP79", "FA1927 / CA12257", "6.7L Power Stroke diesel models require two matching Group 65 batteries replaced together as a pair."),
    ("Ford", "Explorer", "2011-2019", "BCI Group 65", "750 - 850 CCA", "26 in Driver / 22 in Passenger / 11 in Rear", "CF11176", "CA10242", "3.5L EcoBoost and V6 trims benefit from 850 CCA Group 65 AGM batteries in sub-zero temperatures."),
    ("Ford", "Escape", "2013-2019", "BCI Group 96R / Group 48 (H6)", "590 - 760 CCA", "28 in Driver / 28 in Passenger / 11 in Rear", "CF11920", "CA11114", "Battery sits tucked beneath the cowl panel; removing the air filter box makes installation much easier."),
    ("Ford", "Edge", "2015-2024", "BCI Group 48 (H6) AGM", "760 CCA AGM", "28 in Driver / 28 in Passenger / 14 in Rear", "CF11775", "CA11953", "Auto Start-Stop trims require AGM chemistry and a Battery Management System (BMS) reset."),
    ("Ford", "Fusion", "2013-2020", "BCI Group 48 (H6) / Group 96R", "590 - 760 CCA", "27 in Driver / 27 in Passenger", "CF11775", "CA11480", "Hybrid and Energi models house a compact 12V battery inside the trunk side panel rather than under the hood."),
    ("Ford", "Focus", "2012-2018", "BCI Group 96R / Group 48 (H6)", "590 - 760 CCA", "28 in Driver / 28 in Passenger / 12 in Rear", "CF11920", "CA11114", "Dual-clutch automatic transmissions are voltage-sensitive—replace weak batteries promptly."),
    ("Ford", "Mustang", "2015-2023", "BCI Group 96R", "590 CCA", "22 in Driver / 20 in Passenger", "CF11775", "CA11954", "Compact Group 96R sits inside a dedicated battery box on the passenger cowl."),
    ("Ford", "Mustang", "2024-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "22 in Driver / 20 in Passenger", "CF12772", "CA13140", "7th-gen S650 Mustang upgraded to a higher-capacity Group 48 (H6) AGM battery."),
    ("Ford", "Bronco", "2021-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "16 in Driver / 16 in Passenger / 12 in Rear", "CF12772", "CA12951", "Full-size Bronco uses twin short 16-inch wiper blades and requires an AGM battery for Start-Stop."),
    ("Ford", "Ranger", "2019-2023", "BCI Group 48 (H6) AGM", "760 CCA AGM", "22 in Driver / 18 in Passenger", "CF12772", "CA12775", "2.3L EcoBoost midsize truck requires Group 48 (H6) AGM with BMS reset after replacement."),
    ("Ford", "Transit-250", "2015-2026", "BCI Group 49 (H8) AGM", "900 CCA AGM", "28 in Driver / 21 in Passenger", "CF11921", "CA11955", "Battery is located underneath the driver seat pedestal; heavy-duty trims may carry dual H8 AGM units."),
    ("Chevrolet", "Silverado 1500", "2007-2013", "BCI Group 48 (H6)", "730 CCA", "22 in Driver / 22 in Passenger", "No Factory Cabin Filter", "CA8755A", "GMT900 generation uses standard J-hook wipers and a top-post Group 48 battery."),
    ("Chevrolet", "Silverado 2500HD", "2020-2026", "BCI Group 94R (H7) AGM (Dual on Duramax)", "800 CCA AGM", "22 in Driver / 22 in Passenger", "CF11966", "CA12405", "6.6L Duramax diesel trucks use twin Group 94R (H7) AGM batteries for high-torque cold starts."),
    ("Chevrolet", "Tahoe", "2015-2020", "BCI Group 94R (H7) AGM", "800 CCA AGM", "22 in Driver / 22 in Passenger / 12 in Rear", "CF11809", "CA8755A", "800 CCA AGM handles rear HVAC blowers, power liftgates, and severe winter cranking."),
    ("Chevrolet", "Tahoe", "2021-2026", "BCI Group 94R (H7) AGM", "800 CCA AGM", "24 in Driver / 22 in Passenger / 12 in Rear", "CF11966", "CA12404", "Full-size SUV platform requires Group 94R (H7) AGM to support Auto Start-Stop electronics."),
    ("Chevrolet", "Suburban", "2021-2026", "BCI Group 94R (H7) AGM", "800 CCA AGM", "24 in Driver / 22 in Passenger / 12 in Rear", "CF11966", "CA12404", "Identical electrical and filter architecture to the 2021+ Tahoe."),
    ("Chevrolet", "Equinox", "2010-2017", "BCI Group 47 (H5)", "600 - 650 CCA", "24 in Driver / 17 in Passenger / 13 in Rear", "CF10775", "CA10465", "Standard Group 47 (H5) top-post fitment with easily accessible glovebox cabin filter."),
    ("Chevrolet", "Equinox", "2025-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24 in Driver / 18 in Passenger / 12 in Rear", "CF11966", "CA13210", "4th-gen Equinox requires Group 48 (H6) AGM for idle stop-start reliability."),
    ("Chevrolet", "Malibu", "2016-2025", "BCI Group 47 (H5) / Group 48 (H6) AGM", "650 - 760 CCA", "26 in Driver / 18 in Passenger", "CF11966", "CA12085", "Start-Stop equipped 1.5T trims require an AGM replacement battery."),
    ("Chevrolet", "Cruze", "2011-2015", "BCI Group 47 (H5)", "600 CCA", "24 in Driver / 18 in Passenger", "CF10775", "CA10989", "1st-gen Cruze uses Group 47 (H5); verify pinch-tab wiper connector style."),
    ("Chevrolet", "Cruze", "2016-2019", "BCI Group 47 (H5) / Group 48 (H6) AGM", "650 - 760 CCA", "28 in Driver / 24 in Passenger", "CF11966", "CA12112", "Battery is mounted in the rear trunk floor; AGM is mandatory on Auto Stop-Start models."),
    ("Chevrolet", "Colorado", "2015-2022", "BCI Group 48 (H6) / Group 94R (H7) AGM", "760 - 800 CCA", "22 in Driver / 18 in Passenger", "CF11966", "CA11959", "2.8L Duramax diesel trims use the larger Group 94R (H7) AGM battery tray."),
    ("Chevrolet", "Colorado", "2023-2026", "BCI Group 94R (H7) AGM", "800 CCA AGM", "22 in Driver / 18 in Passenger", "CF11966", "CA13115", "3rd-gen 2.7L Turbo Colorado standardizes on Group 94R (H7) AGM."),
    ("Chevrolet", "Trax", "2024-2026", "BCI Group 47 (H5) AGM", "650 CCA AGM", "26 in Driver / 16 in Passenger / 10 in Rear", "CF11966", "CA13150", "Redesigned 2024+ Trax uses Group 47 (H5) AGM with Auto Start-Stop."),
    ("GMC", "Sierra 1500", "2014-2018", "BCI Group 94R (H7) AGM", "800 CCA AGM", "22 in Driver / 22 in Passenger", "CF11809", "CA8755A", "Shares battery tray, wiper arms, and filter housing with 2014-2018 Silverado 1500."),
    ("GMC", "Yukon", "2021-2026", "BCI Group 94R (H7) AGM", "800 CCA AGM", "24 in Driver / 22 in Passenger / 12 in Rear", "CF11966", "CA12404", "800 CCA Group 94R (H7) AGM supports heavy Denali electronics and cold starts."),
    ("GMC", "Acadia", "2017-2023", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24 in Driver / 20 in Passenger / 11 in Rear", "CF11966", "CA12166", "Requires Group 48 (H6) AGM to prevent Start-Stop charging alerts."),
    ("GMC", "Terrain", "2018-2024", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24 in Driver / 18 in Passenger / 12 in Rear", "CF11966", "CA12260", "Identical maintenance part numbers to the 2018-2024 Chevy Equinox."),
    ("RAM", "1500", "2013-2018", "BCI Group 94R (H7)", "730 - 800 CCA", "22 in Driver / 22 in Passenger", "CF11671", "CA9401", "2016+ models include factory cabin air filter door behind the glovebox."),
    ("RAM", "2500", "2019-2026", "BCI Group 94R (H7) AGM (Dual on 6.7L Cummins)", "800 CCA AGM", "22 in Driver / 22 in Passenger", "CF11671", "CA12376", "Cummins turbo-diesel trims use dual Group 94R (H7) AGM batteries on opposite fender aprons."),
    ("Dodge", "Charger", "2011-2023", "BCI Group 49 (H8) AGM", "850 - 900 CCA AGM", "24 in Driver / 21 in Passenger", "CF11177", "CA11257", "Battery sits in the trunk spare-tire well and requires a vented Group 49 (H8) AGM unit."),
    ("Dodge", "Challenger", "2011-2023", "BCI Group 49 (H8) AGM", "850 - 900 CCA AGM", "24 in Driver / 21 in Passenger", "CF11177", "CA11257", "Trunk-mounted Group 49 (H8) AGM battery; connect external vent tube during installation."),
    ("Dodge", "Durango", "2016-2026", "BCI Group 94R (H7) AGM", "800 CCA AGM", "22 in Driver / 21 in Passenger / 11 in Rear", "CF11183", "CA10755", "Battery is located inside the cabin under the front passenger seat and requires vented AGM construction."),
    ("Dodge", "Grand Caravan", "2011-2020", "BCI Group 48 (H6)", "730 CCA", "26 in Driver / 20 in Passenger / 16 in Rear", "CF10743", "CA11050", "3.6L Pentastar V6 uses standard top-post Group 48 (H6) with J-hook wipers."),
    ("Chrysler", "Pacifica", "2017-2026", "BCI Group 48 (H6) AGM + AUX14", "760 CCA AGM", "26 in Driver / 20 in Passenger / 14 in Rear", "CF12283", "CA12091", "Gas models carry both a main Group 48 AGM and an AUX14 Start-Stop battery—test both if Start-Stop fails."),
    ("Jeep", "Wrangler JK", "2007-2017", "BCI Group 48 (H6)", "700 - 760 CCA", "15 in Driver / 15 in Passenger / 13 in Rear", "CF11777", "CA10348", "Uses dual 15-inch front blades; 2011+ models accept two-piece CF11777 cabin filters."),
    ("Jeep", "Grand Cherokee WL", "2022-2026", "BCI Group 94R (H7) AGM", "800 CCA AGM", "24 in Driver / 21 in Passenger / 12 in Rear", "CF12935", "CA12934", "5th-gen WL Grand Cherokee uses a vented Group 94R (H7) AGM battery under the front seat."),
    ("Jeep", "Cherokee KL", "2014-2023", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 18 in Passenger / 14 in Rear", "CF12000", "CA11877", "AGM chemistry is essential for Jeep Stop-Start voltage stability."),
    ("Jeep", "Compass", "2017-2026", "BCI Group 47 (H5) AGM + AUX14", "650 CCA AGM", "24 in Driver / 18 in Passenger / 10 in Rear", "CF12450", "CA12066", "2nd-gen Compass uses a primary Group 47 AGM paired with a smaller AUX14 auxiliary battery.")
]

with open("data/auto_master.json", "r", encoding="utf-8") as f:
    records = json.load(f)

seen = {r["slug"] for r in records}
for make, model, years, bat_grp, cca, wipers, cab_f, eng_f, adv in EXTRA_1:
    slug = re.sub(r"[^a-z0-9]+", "-", f"{years}-{make}-{model}-battery-wiper-filter-size".lower()).strip("-")
    if slug in seen: continue
    seen.add(slug)
    clean_bat = bat_grp.split("/")[0].strip()
    records.append({"slug": slug, "make": make, "model": model, "full_name": f"{make} {model}", "years": years, "battery_group": bat_grp, "cca": cca, "wipers": wipers, "cabin_filter": cab_f, "engine_filter": eng_f, "advisory": adv, "battery_query": f"{clean_bat} car battery {years} {make} {model}"})

with open("data/auto_master.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
print(f"Potongan 1 selesai. Total stok: {len(records)} kendaraan.")
