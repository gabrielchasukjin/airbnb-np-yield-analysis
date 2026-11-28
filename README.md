# National Park & Premier California Gateway Airbnb (STR) Yield Analysis (Palo Alto Base)

A data-driven short-term rental (STR) real estate investment analysis comparing **19 premier National Park and California destination gateway markets** across **California (including Lake Tahoe and Napa Valley), Utah, and Arizona**, calibrated with drive times and travel routes from **Palo Alto, CA**.

This toolkit evaluates each market by **home acquisition price**, **projected annual host revenue** (both market-average 50th-percentile hosts and top-quartile 75th-percentile amenity-optimized hosts), **gross rental yield**, **net operating income (NOI)**, **unlevered cap rate**, **levered cash-on-cash return**, **drive time from Palo Alto**, and **local STR regulatory risk**.

## Saved Master Comparison Table (19 Markets — Palo Alto Drive Baseline)

| Rank | Market | State | National Park / Destination Gateway | Drive (Palo Alto) | Median Home Price | Avg Annual Rev | Top-Quartile Rev | Avg Gross Yield | Top Gross Yield | Avg Cap Rate | Top Cap Rate | Top Cash-on-Cash | Reg Risk |
| :---: | :--- | :---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| **1** | **Twentynine Palms** | CA | Joshua Tree NP (North Gate) | 7.75h (495 mi) | $330,000 | $45,200 | $68,000 | 13.7% | **20.6%** | 8.7% | **14.8%** | **+28.5%** | Moderate |
| **2** | **Joshua Tree** | CA | Joshua Tree NP (West Gate) | 7.5h (480 mi) | $435,000 | $56,600 | $84,500 | 13.0% | **19.4%** | 8.6% | **14.2%** | **+28.3%** | Moderate |
| **3** | **Three Rivers** | CA | Sequoia & Kings Canyon NP | **3.75h (230 mi)** | $535,000 | $67,200 | $96,500 | 12.6% | **18.0%** | 8.3% | **13.1%** | **+25.4%** | Low-Moderate |
| **4** | **Yucca Valley** | CA | Joshua Tree NP (West Corridor) | 7.25h (470 mi) | $475,000 | $56,800 | $82,000 | 12.0% | **17.3%** | 7.8% | **12.4%** | **+22.4%** | Moderate-High |
| **5** | **Oakhurst / Bass Lake** | CA | Yosemite NP (South Gate) | **3.25h (185 mi)** | $585,000 | $54,500 | $98,000 | 9.3% | **16.8%** | 5.3% | **12.0%** | **+21.6%** | Moderate |
| **6** | **Williams** | AZ | Grand Canyon NP (South Rim) | 10.25h (675 mi) | $440,000 | $40,500 | $64,000 | 9.2% | **14.6%** | 5.9% | **10.6%** | **+15.7%** | Low |
| **7** | **Mariposa** | CA | Yosemite NP (Hwy 140 Gate) | **3.0h (165 mi)** | $518,000 | $47,100 | $74,000 | 9.1% | **14.3%** | 5.1% | **9.6%** | **+12.7%** | Moderate |
| **8** | **Panguitch** | UT | Bryce Canyon NP Gateway | 10.5h (690 mi) | $345,000 | $30,600 | $48,500 | 8.9% | **14.1%** | 5.3% | **9.8%** | **+12.5%** | Low |
| **9** | **Hurricane** | UT | Zion NP Resort Corridor | 9.75h (635 mi) | $710,000 | $55,400 | $95,000 | 7.8% | **13.4%** | 5.2% | **10.1%** | **+15.4%** | Moderate |
| **10** | **Cottonwood** | AZ | Verde Valley / Sedona Overflow | 10.75h (700 mi) | $535,000 | $38,100 | $78,000 | 7.1% | **14.6%** | 4.3% | **11.0%** | **+17.7%** | Low |
| **11** | **Page** | AZ | Lake Powell & Antelope Canyon | 11.5h (755 mi) | $410,000 | $34,600 | $54,000 | 8.4% | **13.2%** | 5.1% | **9.2%** | **+10.8%** | Low |
| **12** | **Napa Valley (Napa / Calistoga)** | CA | Napa Valley Wine Country & State Parks | **1.5h (85 mi)** | $900,000 | $68,000 | $125,000 | 7.6% | **13.9%** | 4.5% | **10.2%** | **+15.9%** | Severe |
| **13** | **South Lake Tahoe** | CA | Lake Tahoe Basin (South Shore) | **3.75h (220 mi)** | $950,000 | $74,000 | $118,000 | 7.8% | **12.4%** | 4.6% | **8.7%** | **+10.2%** | High |
| **14** | **Kanab** | UT | Zion, Bryce & North Rim Hub | 10.5h (685 mi) | $415,000 | $31,900 | $52,000 | 7.7% | **12.5%** | 4.6% | **8.8%** | **+9.4%** | Low |
| **15** | **Flagstaff** | AZ | Grand Canyon & Snowbowl | 10.75h (705 mi) | $650,000 | $46,900 | $75,000 | 7.2% | **11.5%** | 4.5% | **8.3%** | **+8.3%** | Low-Moderate |
| **16** | **Sedona** | AZ | Red Rock & Grand Canyon South | 11.0h (715 mi) | $925,000 | $63,400 | $108,000 | 6.9% | **11.7%** | 4.5% | **8.7%** | **+10.4%** | Moderate |
| **17** | **Moab** | UT | Arches & Canyonlands NP | 12.5h (840 mi) | $750,000 | $55,100 | $89,000 | 7.4% | **11.9%** | 4.9% | **8.9%** | **+10.6%** | Severe |
| **18** | **North Lake Tahoe / Tahoe City** | CA | Lake Tahoe Basin (Palisades / Northstar) | **3.5h (215 mi)** | $1,250,000 | $81,000 | $132,000 | 6.5% | **10.6%** | 3.6% | **7.3%** | **+4.8%** | Moderate |
| **19** | **La Verkin** | UT | Zion NP (20-Min Basecamp) | 9.8h (640 mi) | $585,000 | $34,700 | $58,000 | 5.9% | **9.9%** | 3.4% | **6.9%** | **+3.0%** | Moderate |

## Repository Structure

```text
airbnb-np-yield-analysis/
├── analyze_yields.py                        # Core Python underwriting & ranking engine
├── data/
│   ├── str_markets_ca_ut_az.json            # Curated 19-market dataset with data provenance & Palo Alto travel distances
│   └── str_yield_rankings.csv               # Generated full rankings with itemized OpEx, Cap Rate & Cash-on-Cash metrics
├── reports/
│   ├── MARKET_ANALYSIS_REPORT.md            # Comprehensive investor report & regulatory playbook
│   ├── METHODOLOGY_AND_PROOF.md             # Line-by-line mathematical proof, formulas, worked examples & source citations
│   └── TWENTYNINE_PALMS_CASE_STUDY.md       # Live Airbnb listing case study (Price-adjusted yields & break-even years across 1BR/2BR/3BR tiers)
└── dashboard/
    └── index.html                           # Interactive HTML underwriting calculator & comparison dashboard
```

## Quick Start

Run the analysis pipeline (uses Python 3 standard library):

```bash
python3 analyze_yields.py
```

Open the interactive underwriting dashboard in your browser:

```bash
open dashboard/index.html
```
