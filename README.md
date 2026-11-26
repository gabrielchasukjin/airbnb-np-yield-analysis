# National Park Gateway Airbnb (STR) Yield Analysis (CA, UT & AZ)

A data-driven short-term rental (STR) real estate investment analysis comparing **16 National Park gateway markets** across **California, Utah, and Arizona**.

This toolkit evaluates each market by **home acquisition price**, **projected annual host revenue** (both market-average 50th-percentile hosts and top-quartile 75th-percentile amenity-optimized hosts), **gross rental yield**, **net operating income (NOI)**, **unlevered cap rate**, **levered cash-on-cash return**, **drive time from Southern California**, and **local STR regulatory risk**.

## Repository Structure

```text
airbnb-np-yield-analysis/
├── analyze_yields.py                  # Core Python underwriting & ranking engine
├── data/
│   ├── str_markets_ca_ut_az.json      # Curated 16-market dataset (AirDNA / Rabbu / Zillow benchmarks)
│   └── str_yield_rankings.csv         # Generated full rankings with Cap Rate & Cash-on-Cash metrics
├── reports/
│   └── MARKET_ANALYSIS_REPORT.md      # Comprehensive investor report & regulatory playbook
└── dashboard/
    └── index.html                     # Interactive HTML underwriting calculator & comparison dashboard
```

## Quick Start

Run the analysis pipeline (zero external dependencies required; uses Python 3 standard library):

```bash
python3 analyze_yields.py
```

Open the interactive underwriting dashboard in your browser:

```bash
open dashboard/index.html
```

## Markets Covered

- **California (6 Markets):** Twentynine Palms (Joshua Tree North), Three Rivers (Sequoia & Kings Canyon), Joshua Tree (West Gate), Yucca Valley, Oakhurst / Bass Lake (Yosemite South), Mariposa (Yosemite Hwy 140).
- **Arizona (5 Markets):** Williams (Grand Canyon South Rim), Cottonwood (Verde Valley / Sedona Overflow), Page (Lake Powell & Antelope Canyon), Flagstaff, Sedona.
- **Utah (5 Markets):** Panguitch (Bryce Canyon Gateway), Kanab (Zion / Bryce / Grand Canyon North Rim Hub), Hurricane (Zion Resort Corridor), La Verkin (Zion Basecamp), Moab (Arches & Canyonlands).
