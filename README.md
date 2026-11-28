# National Park & Premier California Gateway Airbnb (STR) Yield Analysis (Palo Alto Base)

A data-driven short-term rental (STR) real estate investment analysis comparing **19 premier National Park and California destination gateway markets** across **California (including Lake Tahoe and Napa Valley), Utah, and Arizona**, calibrated with drive times and travel routes from **Palo Alto, CA**.

Live Research Monograph & Interactive Visualizations: **[https://gabrielchasukjin.github.io/airbnb-np-yield-analysis/](https://gabrielchasukjin.github.io/airbnb-np-yield-analysis/)**

This toolkit evaluates each market across the full host performance distribution—**Top 15% ($P_{85}$, design & heated-pool/hot-tub optimized)**, **Top-Quartile ($P_{75}$)**, **Average Case ($P_{50}$ median)**, and **Bottom 15% ($P_{15}$, un-amenitized commodity homes)**—measuring **Years Until Money Back** (both Gross Break-Even $\text{Home Price} \div \text{Annual Rev}$ and Net NOI Break-Even $\text{Home Price} \div \text{Net NOI}$), **unlevered cap rate**, **levered cash-on-cash return**, **drive time from Palo Alto**, and **local STR regulatory risk**.

## Saved Master Comparison Table: Years Until Money Back (Top 15% vs. Average vs. Bottom 15% — Palo Alto Base)

| Rank | Market | State | National Park / Destination Gateway | Drive (Palo Alto) | Median Home Price | Top 15% Rev ($P_{85}$) | Avg Rev ($P_{50}$) | Bot 15% Rev ($P_{15}$) | **Top 15% Yrs Back (Gross / Net)** | **Average Yrs Back (Gross / Net)** | **Bottom 15% Yrs Back (Gross / Net)** | Top 15% Cap / CoC | Reg Risk |
| :---: | :--- | :---: | :--- | :---: | ---: | ---: | ---: | ---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **Twentynine Palms** | CA | Joshua Tree NP (North Gate) | 7.75h (495 mi) | $330,000 | $78,000 | $45,200 | $25,500 | **4.23y / 5.73y** | 7.30y / 11.46y | 12.94y / 29.09y | **17.5% / +37.2%** | Moderate |
| **2** | **Joshua Tree** | CA | Joshua Tree NP (West Gate) | 7.50h (480 mi) | $435,000 | $97,500 | $56,600 | $31,800 | **4.46y / 5.93y** | 7.69y / 11.67y | 13.68y / 28.63y | **16.9% / +37.6%** | Moderate |
| **3** | **Three Rivers** | CA | Sequoia & Kings Canyon NP | **3.75h (230 mi)** | $535,000 | $111,000 | $67,200 | $39,500 | **4.82y / 6.45y** | 7.96y / 12.09y | 13.54y / 27.37y | **15.5% / +34.1%** | Low-Moderate |
| **4** | **Yucca Valley** | CA | Joshua Tree NP (West Corridor) | 7.25h (470 mi) | $475,000 | $94,500 | $56,800 | $32,500 | **5.03y / 6.79y** | 8.36y / 12.91y | 14.62y / 31.28y | **14.7% / +30.6%** | Moderate-High |
| **5** | **Oakhurst / Bass Lake** | CA | Yosemite NP (South Gate) | **3.25h (185 mi)** | $585,000 | $113,000 | $54,500 | $31,500 | **5.18y / 7.02y** | 10.73y / 18.81y | 18.57y / 54.39y | **14.2% / +30.0%** | Moderate |
| **6** | **Cottonwood** | AZ | Verde Valley / Sedona Overflow | 10.75h (700 mi) | $535,000 | $89,500 | $38,100 | $22,500 | **5.98y / 7.77y** | 14.04y / 23.32y | 23.78y / 57.65y | **12.9% / +24.6%** | Low |
| **7** | **Williams** | AZ | Grand Canyon NP (South Rim) | 10.25h (675 mi) | $440,000 | $73,500 | $40,500 | $24,000 | **5.99y / 8.01y** | 10.86y / 17.00y | 18.33y / 38.69y | **12.5% / +22.3%** | Low |
| **8** | **Napa Valley (Napa / Calistoga)** | CA | Napa Valley Wine Country & State Parks | **1.50h (85 mi)** | $900,000 | $144,000 | $68,000 | $41,000 | **6.25y / 8.29y** | 13.24y / 22.29y | 21.95y / 54.91y | **12.1% / +23.4%** | Severe |
| **9** | **Hurricane** | UT | Zion NP Resort Corridor | 9.75h (635 mi) | $710,000 | $110,000 | $55,400 | $32,500 | **6.45y / 8.32y** | 12.82y / 19.32y | 21.85y / 43.08y | **12.0% / +22.6%** | Moderate |
| **10** | **Panguitch** | UT | Bryce Canyon NP Gateway | 10.50h (690 mi) | $345,000 | $55,500 | $30,600 | $18,500 | **6.22y / 8.61y** | 11.27y / 18.75y | 18.65y / 43.71y | **11.6% / +18.3%** | Low |
| **11** | **Mariposa** | CA | Yosemite NP (Hwy 140 Gate) | **3.00h (165 mi)** | $518,000 | $85,000 | $47,100 | $28,000 | **6.09y / 8.70y** | 11.00y / 19.82y | 18.50y / 55.67y | **11.5% / +19.5%** | Moderate |
| **12** | **Page** | AZ | Lake Powell & Antelope Canyon | 11.50h (755 mi) | $410,000 | $62,000 | $34,600 | $20,500 | **6.61y / 9.14y** | 11.85y / 19.58y | 20.00y / 47.57y | **10.9% / +16.7%** | Low |
| **13** | **Moab** | UT | Arches & Canyonlands NP | 12.50h (840 mi) | $750,000 | $102,000 | $55,100 | $33,000 | **7.35y / 9.61y** | 13.61y / 20.57y | 22.73y / 44.31y | **10.4% / +16.5%** | Severe |
| **14** | **Kanab** | UT | Zion, Bryce & North Rim Hub | 10.50h (685 mi) | $415,000 | $59,500 | $31,900 | $19,000 | **6.97y / 9.63y** | 13.01y / 21.88y | 21.84y / 53.63y | **10.4% / +14.8%** | Low |
| **15** | **South Lake Tahoe** | CA | Lake Tahoe Basin (South Shore) | **3.75h (220 mi)** | $950,000 | $136,000 | $74,000 | $43,000 | **6.99y / 9.63y** | 12.84y / 21.87y | 22.09y / 59.97y | **10.4% / +16.9%** | High |
| **16** | **Sedona** | AZ | Red Rock & Grand Canyon South | 11.00h (715 mi) | $925,000 | $124,000 | $63,400 | $38,000 | **7.46y / 9.72y** | 14.59y / 22.46y | 24.34y / 49.49y | **10.3% / +16.5%** | Moderate |
| **17** | **Flagstaff** | AZ | Grand Canyon & Snowbowl | 10.75h (705 mi) | $650,000 | $86,000 | $46,900 | $28,000 | **7.56y / 10.20y** | 13.86y / 22.24y | 23.21y / 51.69y | **9.8% / +14.0%** | Low-Moderate |
| **18** | **North Lake Tahoe / Tahoe City** | CA | Lake Tahoe Basin (Palisades / Northstar) | **3.50h (215 mi)** | $1,250,000 | $152,000 | $81,000 | $47,000 | **8.22y / 11.48y** | 15.43y / 27.46y | 26.60y / 82.13y | **8.7% / +10.7%** | Moderate |
| **19** | **La Verkin** | UT | Zion NP (20-Min Basecamp) | 9.80h (640 mi) | $585,000 | $66,500 | $34,700 | $20,500 | **8.80y / 12.26y** | 16.86y / 29.50y | 28.54y / 78.56y | **8.2% / +7.7%** | Moderate |

## Repository Structure

```text
airbnb-np-yield-analysis/
├── index.html                               # Published editorial monograph, P85/P50/P15 Whisker Plot & Synthesis Matrix
├── analyze_yields.py                        # Core Python underwriting & percentile distribution engine
├── data/
│   ├── str_markets_ca_ut_az.json            # Curated 19-market dataset with P15/P50/P75/P85 revenues & Palo Alto drive times
│   └── str_yield_rankings.csv               # Generated full rankings with itemized OpEx, Cap Rate & Break-Even years
├── reports/
│   ├── MARKET_ANALYSIS_REPORT.md            # Comprehensive investor report & P15/P50/P85 break-even distribution table
│   ├── METHODOLOGY_AND_PROOF.md             # Line-by-line mathematical proof, formulas & source citations
│   └── TWENTYNINE_PALMS_CASE_STUDY.md       # Live Airbnb listing case study (Price-adjusted yields & break-even years across 1BR/2BR/3BR tiers)
└── dashboard/
    └── index.html                           # Copy of interactive research site & underwriting calculator
```

## Quick Start

Run the analysis pipeline (uses Python 3 standard library):

```bash
python3 analyze_yields.py
```

Open the interactive research monograph in your browser:

```bash
open index.html
```
