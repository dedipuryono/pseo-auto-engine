import json, re

VEHICLES = [
    ("Ford", "F-150", "2015-2020", "BCI Group 48 (H6) / Group 94R (H7) AGM", "760 - 800 CCA AGM", "22\" Driver / 22\" Passenger", "CF12150 / FP79", "FA1883 / CA10262", "Auto Start-Stop trims strictly require an AGM battery; reset Battery Management System (BMS) after replacement."),
    ("Ford", "F-150", "2021-2026", "BCI Group 48 (H6) / Group 94R (H7) AGM", "760 - 850 CCA AGM", "22\" Driver / 22\" Passenger", "CF12772 / FP92", "FA1883 / CA10262", "PowerBoost Hybrid and V8 trims often use Group 94R (H7) AGM; perform BMS reset after installing a fresh battery."),
    ("Ford", "Escape", "2020-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24\" Driver / 20\" Passenger / 11\" Rear", "CF12772", "CA12776", "Uses reverse-terminal European H6 AGM footprint; verify pinch-tab wiper connector compatibility."),
    ("Ford", "Explorer", "2020-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24\" Driver / 21\" Passenger / 11\" Rear", "CF12772", "CA12777", "AGM battery is mandatory for factory Auto Start-Stop; reset BMS via headlight/brake sequence."),
    ("Ford", "Bronco Sport", "2021-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24\" Driver / 20\" Passenger / 11\" Rear", "CF12772", "CA12776", "Cold northern winters drop standard flooded voltage below Start-Stop thresholds—stick to AGM replacements."),
    ("Ford", "Maverick", "2022-2026", "BCI Group 48 (H6) AGM (EcoBoost) / Group 140R (Hybrid)", "760 CCA AGM / 470 CCA Hybrid", "22\" Driver / 21\" Passenger", "CF12772", "CA12776", "Hybrid 12V battery sits under the rear passenger bench; EcoBoost models mount H6 AGM under the hood."),
    ("Chevrolet", "Silverado 1500", "2014-2018", "BCI Group 94R (H7) AGM", "800 CCA AGM", "22\" Driver / 22\" Passenger", "CF11809 / 22808781", "A3181C / CA8755A", "Heavy V8 cold-weather cranking benefits from 800+ CCA AGM; top-mounted fuse distribution block lifts off easily."),
    ("Chevrolet", "Silverado 1500", "2019-2026", "BCI Group 94R (H7) AGM", "800 CCA AGM", "22\" Driver / 22\" Passenger", "CF11966 / 13508023", "A3244C / CA12404", "3.0L Duramax diesel trims may specify Group 49 (H8) 900 CCA AGM—check tray length before ordering."),
    ("Chevrolet", "Equinox", "2018-2024", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24\" Driver / 18\" Passenger / 12\" Rear", "CF11966", "CA12260", "AGM chemistry is required to prevent Auto Start-Stop fault messages."),
    ("Chevrolet", "Traverse", "2018-2023", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24\" Driver / 20\" Passenger / 12\" Rear", "CF11966", "CA12166", "3.6L V6 models require 760+ CCA for reliable sub-zero starts."),
    ("GMC", "Sierra 1500", "2019-2026", "BCI Group 94R (H7) AGM", "800 CCA AGM", "22\" Driver / 22\" Passenger", "CF11966 / 13508023", "A3244C / CA12404", "Identical electrical platform to Silverado 1500; Group 94R AGM fits all 5.3L and 6.2L V8 trims."),
    ("RAM", "1500", "2019-2026", "BCI Group 94R (H7) AGM", "800 CCA AGM", "22\" Driver / 22\" Passenger", "CF11671 / 68406048AA", "CA12375", "eTorque mild-hybrid trucks still rely on a standard 12V Group 94R AGM battery for chassis electronics and startup."),
    ("Toyota", "RAV4", "2013-2018", "BCI Group 35", "640 CCA", "26\" Driver / 16\" Passenger / 10\" Rear", "CF10285", "CA10169", "Standard J-hook wiper arms make replacement fast; 640+ CCA Group 35 handles severe winter cold."),
    ("Toyota", "RAV4", "2019-2026", "BCI Group 47 (H5) / LN1 AGM (Hybrid)", "570 - 650 CCA", "26\" Driver / 16\" Passenger / 12\" Rear", "CF12157 / 87139-0E040", "CA12377 (Gas) / CA12289 (Hybrid)", "Gas trims mount Group 47 (H5) under the hood; Hybrid trims house a vented LN1/H4 AGM battery in the right rear trunk."),
    ("Toyota", "Camry", "2018-2024", "BCI Group 47 (H5)", "570 - 650 CCA", "26\" Driver / 20\" Passenger", "CF12157", "CA12377 (Gas) / CA12289 (Hybrid)", "V6 XSE trims can also accommodate slightly longer Group 48 (H6) batteries for extra winter reserve capacity."),
    ("Toyota", "Corolla", "2020-2026", "BCI Group 140R (H4)", "470 - 550 CCA", "28\" Driver / 14\" Passenger", "CF12157", "CA11426", "Compact H4 footprint; ensure hold-down bracket clamps securely onto the bottom base ledge."),
    ("Toyota", "Tacoma", "2016-2023", "BCI Group 24F (Group 27F w/ Tow Pkg)", "700 - 750 CCA", "22\" Driver / 20\" Passenger", "CF10374", "CA11895", "Verify positive terminal orientation (24F has positive on right when facing terminals; standard 24 is reversed)."),
    ("Toyota", "Highlander", "2020-2026", "BCI Group 48 (H6)", "730 CCA", "26\" Driver / 20\" Passenger / 12\" Rear", "CF12157", "CA12289 (Hybrid) / CA12377 (Gas)", "Hybrid models mount the 12V auxiliary battery in the rear cargo quarter panel with an external vent tube."),
    ("Toyota", "4Runner", "2010-2024", "BCI Group 24F", "700 - 750 CCA", "24\" Driver / 20\" Passenger / 12\" Rear", "CF10285", "CA10835", "High-CCA Group 24F AGM is ideal for off-road accessories, winches, and sub-zero overland trips."),
    ("Honda", "CR-V", "2017-2022", "BCI Group 51R", "500 CCA", "26\" Driver / 16\" Passenger / 12\" Rear", "CF11182", "CA12050 (1.5T) / CA12051 (2.0L)", "Group 51R has modest reserve capacity; carrying a compact lithium jump starter is strongly recommended in cold climates."),
    ("Honda", "CR-V", "2023-2026", "BCI Group 47 (H5)", "550 - 650 CCA", "24\" Driver / 19\" Passenger / 12\" Rear", "CF11182", "CA13128 (1.5T)", "Upgraded from 51R to larger European H5 footprint for stronger cold-weather starting performance."),
    ("Honda", "Civic", "2016-2021", "BCI Group 51R", "500 CCA", "26\" Driver / 18\" Passenger", "CF11182", "CA12050 (1.5T) / CA12051 (2.0L)", "Verify 'R' reverse terminal layout (51R) so positive and negative cables reach without stretching."),
    ("Honda", "Civic", "2022-2026", "BCI Group 47 (H5)", "550 - 650 CCA", "24\" Driver / 19\" Passenger", "CF11182", "CA12051 (2.0L) / CA13128 (1.5T)", "11th-generation Civic uses Group 47 (H5); AGM upgrade recommended on Auto Start-Stop trims."),
    ("Honda", "Accord", "2018-2022", "BCI Group 51R", "500 CCA", "26\" Driver / 19\" Passenger", "CF11182", "CA12290 (1.5T) / CA12291 (2.0T)", "1.5T and 2.0T engines use different air filter housings—confirm engine displacement before ordering."),
    ("Honda", "Pilot", "2016-2022", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26\" Driver / 24\" Passenger / 14\" Rear", "CF10134", "CA12061", "9-speed Touring/Elite trims with Auto Start-Stop require Group 48 (H6) AGM."),
    ("Tesla", "Model 3", "2017-2021", "BCI Group 51R 12V AGM (16V Li-Ion on 2022+)", "450 - 500 CCA Deep-Cycle AGM", "26\" Driver / 19\" Passenger", "Dual HEPA/Carbon 2-Pack", "N/A (All-Electric EV)", "Pre-2022 Model 3 uses a 12V lead-acid/AGM battery under the frunk apron; late 2021+ builds switched to 16V Lithium."),
    ("Tesla", "Model Y", "2020-2026", "16V Li-Ion (Early 2020-2021: Group 51R 12V)", "Low-Voltage Chassis Support", "26\" Driver / 20\" Passenger", "Dual HEPA/Carbon 2-Pack", "N/A (All-Electric EV)", "Cabin air filter replacement requires two stacked filters behind the center console passenger side panel."),
    ("Subaru", "Outback", "2020-2026", "BCI Group 25 / Group 48 (H6) AGM", "640 - 760 CCA", "26\" Driver / 18\" Passenger / 16\" Rear", "CF12436", "CA12295", "Auto Start-Stop models benefit heavily from upgrading to a high-reserve AGM battery."),
    ("Subaru", "Forester", "2019-2024", "BCI Group 35 / Q85 Enhanced Flooded/AGM", "640+ CCA", "26\" Driver / 17\" Passenger / 14\" Rear", "CF12436", "CA12295", "Subaru Start-Stop systems require EFB or AGM chemistry to avoid premature sulfation."),
    ("Subaru", "Crosstrek", "2018-2023", "BCI Group 35", "640 CCA", "26\" Driver / 16\" Passenger / 12\" Rear", "CF12436", "CA12295", "Standard Group 35 top-post fitment; upgrade to AGM for cold northern states and Canada."),
    ("Nissan", "Rogue", "2021-2026", "BCI Group 47 (H5) AGM", "600 CCA AGM", "26\" Driver / 17\" Passenger / 12\" Rear", "CF12554", "CA12936", "1.5L VC-Turbo uses Group 47 (H5) AGM to support idle stop-start cycles."),
    ("Nissan", "Altima", "2019-2025", "BCI Group 35 / Group 47 (H5)", "550 - 640 CCA", "26\" Driver / 17\" Passenger", "CF12554", "CA12551", "Check terminal layout before purchase; AWD trims often ship with higher-CCA cold-weather batteries."),
    ("Jeep", "Wrangler JL", "2018-2026", "BCI Group 48 (H6) / Group 94R (H7) AGM + AUX14", "760 - 800 CCA AGM", "15\" Driver / 15\" Passenger", "CF12450", "CA12373", "Non-eTorque JL models have a secondary AUX14 motorcycle-sized battery underneath the main fuse box—replace both together."),
    ("Jeep", "Grand Cherokee", "2016-2021", "BCI Group 94R (H7) AGM", "800 CCA AGM", "22\" Driver / 21\" Passenger / 11\" Rear", "CF11183", "CA10755", "Battery is located inside the cabin underneath the front passenger seat and requires a vented AGM unit."),
    ("Hyundai", "Tucson", "2022-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26\" Driver / 16\" Passenger / 12\" Rear", "CF12820", "CA12947", "Uses European H6 AGM footprint; verify pinch-tab wiper adapter compatibility."),
    ("Hyundai", "Elantra", "2021-2026", "BCI Group 47 (H5)", "570 - 650 CCA", "24\" Driver / 16\" Passenger", "CF12820", "CA12946", "2.0L MPI and 1.6T N-Line use different engine air filter housings."),
    ("Kia", "Sportage", "2023-2026", "BCI Group 48 (H6) AGM", "760 CCA AGM", "26\" Driver / 16\" Passenger / 12\" Rear", "CF12820", "CA12947", "Shares platform with Hyundai Tucson; Group 48 (H6) AGM fits all 2.5L gas trims."),
    ("Kia", "Telluride", "2020-2026", "BCI Group 49 (H8) AGM", "850 - 900 CCA AGM", "26\" Driver / 20\" Passenger / 12\" Rear", "CF12820", "CA11943", "Large Group 49 (H8) AGM delivers high cold-cranking power for 3.8L V6 winter starts."),
    ("Mazda", "CX-5", "2017-2025", "BCI Group 35", "640 CCA", "24\" Driver / 18\" Passenger / 14\" Rear", "CF11811", "CA11259 (2.5L) / CA12553 (2.5T)", "2.5L Turbo models use a larger airbox filter (CA12553) than naturally aspirated 2.5L models."),
    ("Volkswagen", "Tiguan", "2018-2024", "BCI Group 48 (H6) AGM", "760 CCA AGM", "24\" Driver / 21\" Passenger / 13\" Rear", "CF11643", "CA11876", "Requires OBD-II battery adaptation coding (VCDS/OBDeleven) so the alternator charges the new AGM battery properly."),
    ("BMW", "X3", "2018-2024", "BCI Group 49 (H8) AGM", "900 CCA AGM", "26\" Driver / 20\" Passenger / 13\" Rear", "CF12536", "CA12380", "Battery is mounted in the rear cargo floor; must be registered via BMW OBD scan tool to prevent overcharging."),
    ("Mercedes-Benz", "GLC 300", "2016-2022", "BCI Group 48 (H6) / Group 49 (H8) AGM", "760 - 900 CCA AGM", "22\" Driver / 22\" Passenger / 12\" Rear", "CF11855", "CA11955", " strictly requires OEM-spec AGM battery to protect sensitive chassis electronics and Start-Stop modules.")
]

records = []
seen = set()
for make, model, years, bat_grp, cca, wipers, cab_f, eng_f, adv in VEHICLES:
    slug = re.sub(r'[^a-z0-9]+', '-', f"{years}-{make}-{model}-battery-wiper-filter-size".lower()).strip('-')
    if slug in seen: continue
    seen.add(slug)
    clean_bat = bat_grp.split('/')[0].strip()
    records.append({
        "slug": slug,
        "make": make,
        "model": model,
        "full_name": f"{make} {model}",
        "years": years,
        "battery_group": bat_grp,
        "cca": cca,
        "wipers": wipers,
        "cabin_filter": cab_f,
        "engine_filter": eng_f,
        "advisory": adv,
        "battery_query": f"{clean_bat} AGM car battery {years} {make} {model}"
    })

with open("data/auto_master.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
print(f"Generated {len(records)} vehicle fitment records.")