
import json, re

EXTRA_4 = [
    ("Volkswagen", "Jetta", "2019-2026", "BCI Group 47 (H5) / Group 48 (H6) AGM", "650 - 760 CCA", "24 in Driver / 19 in Passenger", "CF11643", "CA12580", "7th-gen Jetta requires OBD-II battery adaptation coding when upgrading capacity or switching to AGM."),
    ("Volkswagen", "Jetta", "2011-2018", "BCI Group 47 (H5) / Group 48 (H6)", "600 - 730 CCA", "24 in Driver / 19 in Passenger", "CF10373", "CA11503", "6th-gen Jetta uses European H5/H6 reverse-terminal top-post batteries."),
    ("Volkswagen", "Atlas", "2018-2026", "BCI Group 48 (H6) / Group 94R (H7) AGM", "760 - 800 CCA", "26 in Driver / 22 in Passenger / 14 in Rear", "CF11643", "CA11876", "3-row Atlas requires AGM battery adaptation via VCDS or OBDeleven after replacement."),
    ("Volkswagen", "Taos", "2022-2026", "BCI Group 47 (H5) / Group 48 (H6) AGM", "650 - 760 CCA", "26 in Driver / 18 in Passenger / 11 in Rear", "CF11643", "CA12580", "Compact VW crossover uses Group 47 (H5) AGM with Start-Stop system."),
    ("Volkswagen", "Golf GTI", "2015-2021", "BCI Group 47 (H5) / Group 48 (H6) AGM", "650 - 760 CCA", "26 in Driver / 18 in Passenger / 11 in Rear", "CF11643", "CA11876", "Mk7/Mk7.5 GTI uses Group 47 (H5) AGM; register new battery serial number via scan tool."),
    ("Audi", "Q5", "2018-2026", "BCI Group 94R (H7) / Group 49 (H8) AGM", "800 - 900 CCA", "24 in Driver / 20 in Passenger / 14 in Rear", "CF12211", "CA12212", "Battery is located under the rear cargo floor and must be coded via OBD-II after installation."),
    ("Audi", "Q5", "2009-2017", "BCI Group 49 (H8) AGM", "850 - 900 CCA AGM", "24 in Driver / 20 in Passenger / 13 in Rear", "CF11179", "CA10522", "1st-gen Q5 uses a trunk-mounted Group 49 (H8) AGM battery with BEM registration."),
    ("Audi", "A4", "2017-2025", "BCI Group 94R (H7) / Group 49 (H8) AGM", "800 - 900 CCA", "24 in Driver / 20 in Passenger", "CF12211", "CA12212", "B9 A4 houses its AGM battery in the trunk spare-tire compartment."),
    ("Audi", "Q7", "2017-2026", "BCI Group 49 (H8) AGM", "900 CCA AGM", "26 in Driver / 20 in Passenger / 14 in Rear", "CF12211", "CA12213", "Battery sits beneath the front passenger footwell floorboard; requires OBD-II battery registration."),
    ("Audi", "A3", "2015-2020", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26 in Driver / 18 in Passenger", "CF11643", "CA11876", "Shares MQB platform battery and air filters with the Mk7 VW Golf."),
    ("BMW", "330i", "2019-2026", "BCI Group 49 (H8) AGM", "900 CCA AGM", "24 in Driver / 19 in Passenger", "CF12536", "CA12730", "G20 3 Series mounts a Group 49 (H8) AGM battery in the trunk; register replacement via BimmerLink/ISTA."),
    ("BMW", "328i", "2012-2018", "BCI Group 49 (H8) AGM", "900 CCA AGM", "24 in Driver / 19 in Passenger", "CF11778", "CA11779", "F30 3 Series requires AGM battery registration to prevent intelligent alternator overcharging."),
    ("BMW", "X5", "2019-2026", "BCI Group 49 (H8) AGM", "900 CCA AGM", "26 in Driver / 20 in Passenger / 12 in Rear", "CF12536", "CA12731", "G05 X5 houses its main Group 49 (H8) AGM battery beneath the rear cargo floor."),
    ("BMW", "X5", "2014-2018", "BCI Group 49 (H8) AGM", "900 CCA AGM", "24 in Driver / 20 in Passenger / 13 in Rear", "CF11856", "CA11857", "F15 X5 uses trunk-mounted Group 49 (H8) AGM with mandatory OBD battery registration."),
    ("BMW", "X1", "2016-2022", "BCI Group 48 (H6) / Group 94R (H7) AGM", "760 - 800 CCA", "26 in Driver / 16 in Passenger / 13 in Rear", "CF12158", "CA12159", "F48 X1 mounts the battery under the cowl in the engine bay rather than the trunk."),
    ("Mercedes-Benz", "C 300", "2015-2021", "BCI Group 48 (H6) / Group 94R (H7) AGM", "760 - 800 CCA", "22 in Driver / 22 in Passenger", "CF11855", "CA11955", "W205 C 300 strictly requires OEM-spec AGM battery to support Start-Stop and voltage converter modules."),
    ("Mercedes-Benz", "C 300", "2022-2026", "BCI Group 94R (H7) AGM", "800 CCA AGM", "22 in Driver / 22 in Passenger", "CF13180", "CA13181", "W206 mild-hybrid C 300 uses a Group 94R (H7) AGM 12V chassis battery."),
    ("Mercedes-Benz", "GLE 350", "2020-2026", "BCI Group 49 (H8) AGM", "900 CCA AGM", "26 in Driver / 22 in Passenger / 12 in Rear", "CF12940", "CA12941", "V167 GLE 350 houses its Group 49 (H8) AGM battery underneath the front driver seat."),
    ("Mercedes-Benz", "E 350", "2017-2023", "BCI Group 49 (H8) AGM", "900 CCA AGM", "24 in Driver / 22 in Passenger", "CF12410", "CA11955", "W213 E-Class uses a 900 CCA Group 49 (H8) AGM under the hood."),
    ("Volvo", "XC90", "2016-2026", "BCI Group 49 (H8) AGM + AUX14", "900 CCA AGM", "26 in Driver / 20 in Passenger / 14 in Rear", "CF12220", "CA12221", "Main Group 49 (H8) AGM is in the rear cargo area while a secondary Start-Stop battery sits in the engine bay."),
    ("Volvo", "XC60", "2018-2026", "BCI Group 49 (H8) AGM + AUX14", "900 CCA AGM", "26 in Driver / 20 in Passenger / 14 in Rear", "CF12220", "CA12221", "2nd-gen XC60 uses trunk-mounted Group 49 (H8) AGM plus an auxiliary support battery."),
    ("Buick", "Encore", "2013-2022", "BCI Group 47 (H5)", "600 CCA", "26 in Driver / 14 in Passenger / 10 in Rear", "CF10775", "CA11501", "Subcompact Buick uses top-post Group 47 (H5) with 600+ CCA."),
    ("Buick", "Encore GX", "2020-2026", "BCI Group 47 (H5) AGM", "650 CCA AGM", "26 in Driver / 16 in Passenger / 10 in Rear", "CF11966", "CA12840", "Requires Group 47 (H5) AGM for Auto Start-Stop durability."),
    ("Buick", "Enclave", "2018-2024", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24 in Driver / 20 in Passenger / 12 in Rear", "CF11966", "CA12166", "Shares electrical and filter specs with the 2018-2023 Chevy Traverse."),
    ("Cadillac", "XT5", "2017-2025", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24 in Driver / 20 in Passenger / 12 in Rear", "CF11966", "CA12166", "3.6L V6 luxury crossover requires Group 48 (H6) AGM."),
    ("Cadillac", "Escalade", "2021-2026", "BCI Group 94R (H7) AGM", "800 CCA AGM", "24 in Driver / 22 in Passenger / 12 in Rear", "CF11966", "CA12404", "Full-size luxury SUV uses Group 94R (H7) 800 CCA AGM."),
    ("Lincoln", "Corsair", "2020-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24 in Driver / 20 in Passenger / 11 in Rear", "CF12772", "CA12776", "Shares mechanical and battery architecture with the 2020-2026 Ford Escape."),
    ("Lincoln", "Nautilus", "2019-2023", "BCI Group 48 (H6) AGM", "760 CCA AGM", "28 in Driver / 28 in Passenger / 14 in Rear", "CF11775", "CA11953", "Requires Group 48 (H6) AGM with BMS reset after battery installation."),
    ("Mazda", "MX-5 Miata", "2016-2026", "BCI Group 35 / JIS S46B24L", "500 - 640 CCA", "18 in Driver / 18 in Passenger", "No Factory Cabin Filter", "CA11980", "ND Miata uses dual 18-inch wiper blades and a compact Group 35 / S46B24L battery."),
    ("Toyota", "GR86", "2022-2026", "BCI Group 35", "640 CCA", "22 in Driver / 20 in Passenger", "CF10930", "CA11240", "Shares battery, wiper, and air filter sizes with the 2022-2026 Subaru BRZ."),
    ("Ford", "Transit Connect", "2014-2023", "BCI Group 48 (H6) / Group 96R", "590 - 760 CCA", "28 in Driver / 28 in Passenger", "CF11920", "CA11114", "Commercial compact van uses long twin 28-inch wiper blades."),
    ("Chevrolet", "Bolt EV", "2017-2023", "BCI Group 140R (H4) 12V AGM", "470 CCA AGM", "26 in Driver / 26 in Passenger / 11 in Rear", "CF11966", "All-Electric EV (No Engine Filter)", "Strictly install an AGM Group 140R (H4) 12V battery to support EV contactor startup."),
    ("Nissan", "LEAF", "2018-2025", "BCI Group 51R 12V AGM", "500 CCA AGM", "26 in Driver / 16 in Passenger / 10 in Rear", "CF11177", "All-Electric EV (No Engine Filter)", "2nd-gen LEAF uses a standard Group 51R 12V battery under the hood."),
    ("Hyundai", "Kona Electric", "2019-2025", "BCI Group 47 (H5) 12V AGM", "570 CCA AGM", "26 in Driver / 16 in Passenger / 12 in Rear", "CF12160", "All-Electric EV (No Engine Filter)", "Upgrading the 12V auxiliary battery to a Group 47 (H5) AGM prevents roadside no-start lockouts."),
    ("Kia", "Niro", "2017-2026", "BCI Group 47 (H5) 12V AGM", "570 CCA AGM", "26 in Driver / 16 in Passenger / 11 in Rear", "CF12160", "CA12265 (Hybrid) / N/A (EV)", "EV models use an under-hood Group 47 AGM; Hybrid models integrate 12V reset into the traction pack."),
    ("Tesla", "Model S", "2016-2021", "BCI Group U1 12V Deep-Cycle AGM", "400 CCA AGM", "28 in Driver / 17 in Passenger", "HEPA + Cabin Filter Kit", "All-Electric EV (No Engine Filter)", "Pre-2021 Palladium Model S uses a deep-cycle 12V AGM battery behind the front nosecone."),
    ("Tesla", "Model X", "2016-2021", "BCI Group U1 12V Deep-Cycle AGM", "400 CCA AGM", "28 in Driver / 18 in Passenger", "HEPA + Cabin Filter Kit", "All-Electric EV (No Engine Filter)", "Pre-2021 Model X uses a deep-cycle 12V AGM battery; 2021+ refresh models switched to 16V Lithium."),
    ("Mitsubishi", "Outlander Sport", "2011-2024", "BCI Group 35", "640 CCA", "24 in Driver / 20 in Passenger / 10 in Rear", "CF10140", "CA10910", "Compact Mitsubishi crossover uses standard top-post Group 35 with J-hook wipers."),
    ("Subaru", "BRZ", "2022-2026", "BCI Group 35", "640 CCA", "22 in Driver / 20 in Passenger", "CF10930", "CA11240", "2nd-gen 2.4L flat-four coupe uses Group 35 top-post battery."),
    ("Ford", "Bronco Sport", "2021-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24 in Driver / 20 in Passenger / 11 in Rear", "CF12772", "CA12776", "Shares electrical and filter parts with the 2020-2026 Ford Escape.")
]

with open("data/auto_master.json", "r", encoding="utf-8") as f:
    records = json.load(f)

seen = {r["slug"] for r in records}
for make, model, years, bat_grp, cca, wipers, cab_f, eng_f, adv in EXTRA_4:
    slug = re.sub(r"[^a-z0-9]+", "-", f"{years}-{make}-{model}-battery-wiper-filter-size".lower()).strip("-")
    if slug in seen: continue
    seen.add(slug)
    clean_bat = bat_grp.split("/")[0].strip()
    records.append({"slug": slug, "make": make, "model": model, "full_name": f"{make} {model}", "years": years, "battery_group": bat_grp, "cca": cca, "wipers": wipers, "cabin_filter": cab_f, "engine_filter": eng_f, "advisory": adv, "battery_query": f"{clean_bat} car battery {years} {make} {model}"})

with open("data/auto_master.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
print(f"Potongan 4 selesai. Total stok lengkap: {len(records)} kendaraan!")
