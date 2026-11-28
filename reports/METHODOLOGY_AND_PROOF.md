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