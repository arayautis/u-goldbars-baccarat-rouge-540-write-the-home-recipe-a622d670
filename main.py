#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home-recipe entry to /output/entry.txt."""
import os

ENTRY = """Rouge 540 at Home (10ml, 20% extrait; original inspired-by)
Buy aroma chemicals at Perfumer's Apprentice/CreatingPerfume, absolutes/cedar at Eden Botanicals, perfumer's alcohol (96% ethanol) online/pharmacy.
Measure with 1ml graduated pipettes. Concentrate, 2.00ml total, in a 10ml amber spray bottle, base first: Iso E Super (amberwood) 0.70ml; ambroxan 10% in DPG 0.50; synthetic ambergris/Cetalox 10% 0.02; fir balsam absolute 10% 0.08; Virginia cedarwood 0.08; atranol-free oakmoss absolute 10% 0.02. Heart/top: Hedione 0.30; jasmine sambac absolute 10% 0.10; Safraleine (saffron) 10% 0.06; ethyl maltol 10% in ethanol (sugar cane) 0.14. Swirl 1 min, add 8.00ml perfumer's alcohol in two pours, cap, shake 30 sec.
Macerate 14 days cool/dark, shake daily week 1. Ready when blotter loses raw alcohol/medicinal saffron and dries to sweet amber-wood. Patch-test; wear 2 sprays neck/chest, don't rub. Store upright, dark, away from heat/bathroom; use within 12 months. Flammable."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
