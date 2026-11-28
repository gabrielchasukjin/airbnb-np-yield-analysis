# Methodology, Data Provenance & Line-by-Line Mathematical Proof (P15 / P50 / P75 / P85)

This document provides the complete mathematical formulas, percentile revenue distributions, expense assumptions, worked calculations, and underlying data sources (AirDNA, Rabbu, Zillow/Redfin, and county tax schedules) behind every figure in the 19-market National Park & California Gateway STR analysis.

---

## 1. Exact Mathematical Formulas & Percentile Tiers Used in `analyze_yields.py`

### A. Four Host Performance Percentile Tiers
- **Bottom 15% Host ($P_{15}$ / 15th Percentile):** Un-amenitized, dated interior, no pool/hot tub, passive calendar pricing. Utilities/Maint scaled at $0.90\times$ baseline due to lower occupancy.
- **Average Host ($P_{50}$ / 50th Percentile):** Market-median whole-home listing. Utilities/Maint at $1.00\times$ baseline.
- **Top-Quartile Host ($P_{75}$ / 75th Percentile):** Amenity-optimized host (hot tub, fire pit, modern design). Utilities/Maint at $1.15\times$ baseline.
- **Top 15% Host ($P_{85}$ / 85th Percentile):** Category-killer architectural sanctuary with heated pool/spa, view framing, and dynamic pricing. Utilities/Maint at $1.20\times$ baseline.

### B. Years Until Money Back (Break-Even Horizon Equations)
1. **Gross Break-Even Years ($\text{Price} \div \text{Revenue}$):**
   $$\text{Gross Break-Even (Yrs)} = \frac{\text{Median Home Price}}{\text{Annual Gross Revenue}}$$
2. **Net NOI Break-Even Years ($\text{Price} \div \text{Net NOI}$):**
   $$\text{Net NOI Break-Even (Yrs)} = \frac{\text{Median Home Price}}{\text{Net Operating Income (NOI)}}$$
3. **Levered Upfront Cash-In Payback Years ($\text{Total Cash In} \div \text{Net Cash Flow}$):**
   $$\text{Cash Payback (Yrs)} = \frac{\text{Down Payment (20\%)} + \text{Closing (3\%)} + \$25,000}{\text{NOI} - \text{Annual Debt Service}}$$

---

## 2. Full 19-Market Break-Even Distribution Table (Top 15% vs. Average vs. Bottom 15%)

| Rank | Market | Home Price | P85 Rev (Top 15%) | P50 Rev (Avg) | P15 Rev (Bot 15%) | **Top 15% Gross / Net Yrs** | **Avg (P50) Gross / Net Yrs** | **Bot 15% Gross / Net Yrs** | Top 15% Cap | Avg Cap | Bot 15% Cap |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: | :---: | ---: | ---: | ---: |
| 1 | **Twentynine Palms, CA** | $330,000 | $78,000 | $45,200 | $25,500 | **4.23y / 5.73y** | 7.30y / 11.46y | 12.94y / 29.09y | **17.5%** | 8.7% | 3.4% |
| 2 | **Joshua Tree, CA** | $435,000 | $97,500 | $56,600 | $31,800 | **4.46y / 5.93y** | 7.69y / 11.67y | 13.68y / 28.63y | **16.9%** | 8.6% | 3.5% |
| 3 | **Three Rivers, CA** | $535,000 | $111,000 | $67,200 | $39,500 | **4.82y / 6.45y** | 7.96y / 12.09y | 13.54y / 27.37y | **15.5%** | 8.3% | 3.6% |
| 4 | **Yucca Valley, CA** | $475,000 | $94,500 | $56,800 | $32,500 | **5.03y / 6.79y** | 8.36y / 12.91y | 14.62y / 31.28y | **14.7%** | 7.8% | 3.2% |
| 5 | **Oakhurst / Bass Lake, CA** | $585,000 | $113,000 | $54,500 | $31,500 | **5.18y / 7.02y** | 10.73y / 18.81y | 18.57y / 54.39y | **14.2%** | 5.3% | 1.8% |
| 6 | **Cottonwood, AZ** | $535,000 | $89,500 | $38,100 | $22,500 | **5.98y / 7.77y** | 14.04y / 23.32y | 23.78y / 57.65y | **12.9%** | 4.3% | 1.7% |
| 7 | **Williams, AZ** | $440,000 | $73,500 | $40,500 | $24,000 | **5.99y / 8.01y** | 10.86y / 17.00y | 18.33y / 38.69y | **12.5%** | 5.9% | 2.6% |
| 8 | **Napa Valley (Napa / Calistoga), CA** | $900,000 | $144,000 | $68,000 | $41,000 | **6.25y / 8.29y** | 13.24y / 22.29y | 21.95y / 54.91y | **12.1%** | 4.5% | 1.8% |
| 9 | **Hurricane (Zion Gateway), UT** | $710,000 | $110,000 | $55,400 | $32,500 | **6.45y / 8.32y** | 12.82y / 19.32y | 21.85y / 43.08y | **12.0%** | 5.2% | 2.3% |
| 10 | **Panguitch / Bryce Gateway, UT** | $345,000 | $55,500 | $30,600 | $18,500 | **6.22y / 8.61y** | 11.27y / 18.75y | 18.65y / 43.71y | **11.6%** | 5.3% | 2.3% |
| 11 | **Mariposa, CA** | $518,000 | $85,000 | $47,100 | $28,000 | **6.09y / 8.70y** | 11.00y / 19.82y | 18.50y / 55.67y | **11.5%** | 5.0% | 1.8% |
| 12 | **Page, AZ** | $410,000 | $62,000 | $34,600 | $20,500 | **6.61y / 9.14y** | 11.85y / 19.58y | 20.00y / 47.57y | **10.9%** | 5.1% | 2.1% |
| 13 | **Moab, UT** | $750,000 | $102,000 | $55,100 | $33,000 | **7.35y / 9.61y** | 13.61y / 20.57y | 22.73y / 44.31y | **10.4%** | 4.9% | 2.3% |
| 14 | **Kanab, UT** | $415,000 | $59,500 | $31,900 | $19,000 | **6.97y / 9.63y** | 13.01y / 21.88y | 21.84y / 53.63y | **10.4%** | 4.6% | 1.9% |
| 15 | **Sedona, AZ** | $925,000 | $124,000 | $63,400 | $38,000 | **7.46y / 9.72y** | 14.59y / 22.46y | 24.34y / 49.49y | **10.3%** | 4.5% | 2.0% |
| 16 | **South Lake Tahoe, CA** | $950,000 | $136,000 | $74,000 | $43,000 | **6.99y / 9.63y** | 12.84y / 21.87y | 22.09y / 59.97y | **10.4%** | 4.6% | 1.7% |
| 17 | **Flagstaff, AZ** | $650,000 | $86,000 | $46,900 | $28,000 | **7.56y / 10.20y** | 13.86y / 22.24y | 23.21y / 51.69y | **9.8%** | 4.5% | 1.9% |
| 18 | **North Lake Tahoe / Tahoe City, CA** | $1,250,000 | $152,000 | $81,000 | $47,000 | **8.22y / 11.48y** | 15.43y / 27.46y | 26.60y / 82.13y | **8.7%** | 3.6% | 1.2% |
| 19 | **La Verkin, UT** | $585,000 | $66,500 | $34,700 | $20,500 | **8.80y / 12.26y** | 16.86y / 29.50y | 28.54y / 78.56y | **8.2%** | 3.4% | 1.3% |

---

## Tier-Adjusted Price Basis (each host tier priced on the home it actually takes)

Top-15% revenue comes from pool/spa homes that cost more than the market median, and bottom-15% revenue from cheaper, un-amenitized homes. Here each tier's all-in basis = median price x tier multiplier (P15 0.85x, P50 1.00x, P85 1.30x) + setup CapEx (P15 $12,000, P50 $20,000, P85 $30,000), calibrated from the Twentynine Palms case study. Property tax, insurance and the mortgage scale with the tier price.

| Rank | Market | Park | P85 All-In | P50 All-In | P15 All-In | **Top 15% Gross / Net Yrs** | **Avg Gross / Net Yrs** | **Bot 15% Gross / Net Yrs** | Top 15% Cap / CoC | Avg Cap / CoC |
| :---: | :--- | :--- | ---: | ---: | ---: | :---: | :---: | :---: | :---: | :---: |
| 1 | **Twentynine Palms**, CA | Joshua Tree | $459,000 | $350,000 | $292,500 | **5.88y / 8.22y** | 7.74y / 12.16y | 11.47y / 23.89y | 12.2% / +23.1% | 8.2% / +9.1% |
| 2 | **Joshua Tree**, CA | Joshua Tree | $595,500 | $455,000 | $381,750 | **6.11y / 8.36y** | 8.04y / 12.21y | 12.00y / 23.41y | 12.0% / +23.0% | 8.2% / +9.1% |
| 3 | **Three Rivers**, CA | Sequoia & Kings Canyon | $725,500 | $555,000 | $466,750 | **6.54y / 9.06y** | 8.26y / 12.55y | 11.82y / 22.23y | 11.0% / +19.9% | 8.0% / +8.2% |
| 4 | **Yucca Valley**, CA | Joshua Tree | $647,500 | $495,000 | $415,750 | **6.85y / 9.58y** | 8.71y / 13.45y | 12.79y / 25.38y | 10.4% / +17.5% | 7.4% / +6.2% |
| 5 | **Oakhurst / Bass Lake**, CA | Yosemite | $790,500 | $605,000 | $509,250 | **7.00y / 9.88y** | 11.10y / 19.45y | 16.17y / 41.08y | 10.1% / +16.5% | 5.1% / -2.8% |
| 6 | **Cottonwood**, AZ | Sedona / Red Rock | $725,500 | $555,000 | $466,750 | **8.11y / 10.78y** | 14.57y / 24.19y | 20.74y / 46.39y | 9.3% / +13.2% | 4.1% / -6.7% |
| 7 | **Williams**, AZ | Grand Canyon | $602,000 | $460,000 | $386,000 | **8.19y / 11.25y** | 11.36y / 17.77y | 16.08y / 31.97y | 8.9% / +11.6% | 5.6% / -0.7% |
| 8 | **Hurricane (Zion Gateway)**, UT | Zion | $953,000 | $730,000 | $615,500 | **8.66y / 11.41y** | 13.18y / 19.86y | 18.94y / 35.34y | 8.8% / +11.3% | 5.0% / -3.5% |
| 9 | **Napa Valley (Napa / Calistoga)**, CA | Napa Valley | $1,200,000 | $920,000 | $777,000 | **8.33y / 11.48y** | 13.53y / 22.78y | 18.95y / 42.13y | 8.7% / +11.2% | 4.4% / -6.3% |
| 10 | **Panguitch / Bryce Gateway**, UT | Bryce Canyon | $478,500 | $365,000 | $305,250 | **8.62y / 12.27y** | 11.93y / 19.83y | 16.50y / 36.23y | 8.2% / +8.9% | 5.0% / -2.5% |
| 11 | **Mariposa**, CA | Yosemite | $703,400 | $538,000 | $452,300 | **8.28y / 12.43y** | 11.42y / 20.58y | 16.15y / 41.98y | 8.0% / +8.5% | 4.9% / -3.8% |
| 12 | **Page**, AZ | Lake Powell (Glen Canyon) | $563,000 | $430,000 | $360,500 | **9.08y / 12.93y** | 12.43y / 20.53y | 17.59y / 38.86y | 7.7% / +7.3% | 4.9% / -3.5% |
| 13 | **Moab**, UT | Arches & Canyonlands | $1,005,000 | $770,000 | $649,500 | **9.85y / 13.20y** | 13.97y / 21.11y | 19.68y / 36.34y | 7.6% / +6.7% | 4.7% / -4.7% |
| 14 | **Sedona**, AZ | Sedona / Red Rock | $1,232,500 | $945,000 | $798,250 | **9.94y / 13.30y** | 14.91y / 22.95y | 21.01y / 40.03y | 7.5% / +6.4% | 4.4% / -6.4% |
| 15 | **South Lake Tahoe**, CA | Lake Tahoe | $1,265,000 | $970,000 | $819,500 | **9.30y / 13.46y** | 13.11y / 22.33y | 19.06y / 45.14y | 7.4% / +6.1% | 4.5% / -6.0% |
| 16 | **Kanab**, UT | Zion | $569,500 | $435,000 | $364,750 | **9.57y / 13.60y** | 13.64y / 22.94y | 19.20y / 43.76y | 7.3% / +5.9% | 4.4% / -5.4% |
| 17 | **Flagstaff**, AZ | Grand Canyon | $875,000 | $670,000 | $564,500 | **10.17y / 14.17y** | 14.29y / 22.93y | 20.16y / 41.65y | 7.1% / +4.7% | 4.4% / -6.0% |
| 18 | **North Lake Tahoe / Tahoe City**, CA | Lake Tahoe | $1,655,000 | $1,270,000 | $1,074,500 | **10.89y / 16.05y** | 15.68y / 27.90y | 22.86y / 59.36y | 6.2% / +1.1% | 3.6% / -9.9% |
| 19 | **La Verkin**, UT | Zion | $790,500 | $605,000 | $509,250 | **11.89y / 17.13y** | 17.44y / 30.51y | 24.84y / 61.80y | 5.8% / -0.0% | 3.3% / -10.1% |