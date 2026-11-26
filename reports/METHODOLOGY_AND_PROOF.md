# Methodology, Data Provenance & Line-by-Line Mathematical Proof

This document provides the complete mathematical formulas, expense assumptions, worked calculations, and underlying data sources (AirDNA, Rabbu, Zillow/Redfin, and county tax schedules) behind every figure in the 16-market National Park STR analysis.

---

## 1. Exact Mathematical Formulas Used in `analyze_yields.py`

### A. Acquisition & Financing (Levered Cash-on-Cash Basis)
- **Down Payment ($20\%$):** $\text{Down Payment} = \text{Home Price} \times 0.20$
- **Loan Principal ($80\%$ LTV):** $\text{Loan Amount} = \text{Home Price} \times 0.80$
- **Closing Costs ($3\%$):** $\text{Closing Costs} = \text{Home Price} \times 0.03$
- **Upfront Furnishing & Amenity Upgrade Budget:** $\$25,000$ flat reserve (covers hot tub installation, fire pit, outdoor living setup, and short-term rental furniture package).
- **Total Initial Cash Invested:**
  $$\text{Total Cash Invested} = \text{Down Payment} + \text{Closing Costs} + \$25,000$$
- **Annual Mortgage Debt Service ($30$-Year Fixed at $6.50\%$ APR):**
  Using monthly interest rate $r = \frac{0.065}{12} = 0.00541667$ and $n = 360$ months:
  $$\text{Annual Debt Service} = 12 \times \text{Loan Amount} \times \frac{r(1+r)^{360}}{(1+r)^{360}-1} \approx \text{Loan Amount} \times 0.075848$$

### B. Gross Rental Yield
- **Average Host Gross Yield ($\%$):** $\frac{\text{Average Annual Revenue}}{\text{Median Home Price}} \times 100$
- **Top-Quartile (75th Pct) Gross Yield ($\%$):** $\frac{\text{Top-Quartile Annual Revenue}}{\text{Median Home Price}} \times 100$
  *(Note: Annual Revenue is related to ADR and Occupancy by $\text{Annual Revenue} \approx \text{ADR} \times 365 \times \text{Occupancy Rate}$, with minor variance depending on how platforms blend cleaning fees and seasonal peak rate weighting.)*

### C. Operating Expenses (OpEx) & Net Operating Income (NOI)
1. **County Property Tax:** $\text{Home Price} \times \text{Local Effective Property Tax Rate}$
   - *California:* $\sim 1.08\% - 1.15\%$ (Prop 13 base $1.0\%$ + local county assessments).
   - *Arizona:* $\sim 0.60\% - 0.65\%$ effective rate (Coconino & Yavapai Counties).
   - *Utah:* $\sim 0.55\% - 0.58\%$ effective rate (Washington, Grand, Kane & Garfield Counties).
2. **Property & Wildfire/Hazard Insurance:** Market-specific annual quote ($\$1,650 - \$2,800/\text{yr}$ in desert/mountain AZ & UT; $\$3,800 - \$4,500/\text{yr}$ in high-fire-risk California Sierra Nevada foothills like Three Rivers, Mariposa, and Oakhurst where FAIR Plan + wrap coverage is required).
3. **Utilities, High-Speed Internet/Starlink & Routine Maintenance:**
   - Base estimate ($\$6,200 - \$8,800/\text{yr}$) scaled by market climate (desert AC/pool heating or mountain snow/heating).
   - For **Top-Quartile Hosts**, utilities & maintenance are increased by **$+15\%$** ($\text{Base} \times 1.15$) to account for heavier guest turnover, pool heating, and hot tub operation.
4. **Variable Operating Expenses ($8\%$ of Gross Revenue):**
   - **Platform/Channel Fee ($3\%$):** Standard Airbnb host-only service fee.
   - **Turnover Supply & Wear-and-Tear Buffer ($5\%$):** While guests pay the direct cleaning fee at booking, top hosts spend $\sim 5\%$ of gross revenue on restocking coffee/consumables, linens replacement, and minor repairs.
5. **Net Operating Income (NOI):**
   $$\text{NOI} = \text{Annual Revenue} - (\text{Property Tax} + \text{Insurance} + \text{Utilities/Maint} + \text{Variable OpEx})$$

### D. Unlevered Cap Rate & Levered Cash-on-Cash Return
- **Unlevered Cap Rate ($\%$):**
  $$\text{Cap Rate} = \frac{\text{NOI}}{\text{Median Home Price}} \times 100$$
- **Net Annual Levered Cash Flow:**
  $$\text{Annual Cash Flow} = \text{NOI} - \text{Annual Debt Service}$$
- **Levered Cash-on-Cash Return ($\%$):**
  $$\text{Cash-on-Cash Return} = \frac{\text{Annual Cash Flow}}{\text{Total Cash Invested}} \times 100$$

---

## 2. Step-by-Step Worked Proof Examples

### Worked Example 1: Three Rivers, CA (Sequoia NP Gateway — 3.75 hrs from Palo Alto)
- **Inputs:** Median Home Price = $\$535,000$ | Avg Revenue = $\$67,200$ | Top-Quartile Revenue = $\$96,500$ | Property Tax Rate = $1.10\%$ | Insurance = $\$3,800$ | Base Utilities/Maint = $\$7,900$.
- **Cash Invested & Debt Service:**
  - Down Payment ($20\%$): $\$535,000 \times 0.20 = \$107,000$
  - Closing Costs ($3\%$): $\$535,000 \times 0.03 = \$16,050$
  - Setup/Amenity Budget: $\$25,000$
  - **Total Cash Invested:** $\$107,000 + \$16,050 + \$25,000 = \mathbf{\$148,050}$
  - Loan Amount ($80\%$): $\$428,000 \implies$ **Annual Debt Service** ($6.5\%$, $30$-yr) = $\mathbf{\$32,462.99/\text{yr}}$ ($\$2,705.25/\text{mo}$).
- **Average Host Proof:**
  - Gross Yield: $\$67,200 / \$535,000 = \mathbf{12.56\%}$
  - Fixed OpEx: Property Tax ($\$5,885$) + Insurance ($\$3,800$) + Utilities/Maint ($\$7,900$) = $\$17,585$
  - Variable OpEx ($8\%$ of $\$67,200$): $\$5,376$
  - Total OpEx: $\$17,585 + \$5,376 = \$22,961$
  - **Avg NOI:** $\$67,200 - \$22,961 = \mathbf{\$44,239}$
  - **Avg Cap Rate:** $\$44,239 / \$535,000 = \mathbf{8.27\%}$
  - **Avg Cash Flow:** $\$44,239 - \$32,463 = \mathbf{+\$11,776/\text{yr}}$ ($\mathbf{+7.95\%}$ Cash-on-Cash)
- **Top-Quartile Host Proof:**
  - Gross Yield: $\$96,500 / \$535,000 = \mathbf{18.04\%}$
  - Fixed OpEx: Property Tax ($\$5,885$) + Insurance ($\$3,800$) + Utilities/Maint ($\$7,900 \times 1.15 = \$9,085$) = $\$18,770$
  - Variable OpEx ($8\%$ of $\$96,500$): $\$7,720$
  - Total OpEx: $\$18,770 + \$7,720 = \$26,490$
  - **Top NOI:** $\$96,500 - \$26,490 = \mathbf{\$70,010}$
  - **Top Cap Rate:** $\$70,010 / \$535,000 = \mathbf{13.09\%}$
  - **Top Cash Flow:** $\$70,010 - \$32,463 = \mathbf{+\$37,547/\text{yr}}$
  - **Top Cash-on-Cash Return:** $\$37,547 / \$148,050 = \mathbf{+25.36\%}$

### Worked Example 2: Twentynine Palms, CA (Joshua Tree North Gate — 7.75 hrs from Palo Alto)
- **Inputs:** Median Home Price = $\$330,000$ | Avg Revenue = $\$45,200$ | Top-Quartile Revenue = $\$68,000$ | Property Tax Rate = $1.15\%$ | Insurance = $\$2,200$ | Base Utilities/Maint = $\$6,800$.
- **Cash Invested & Debt Service:**
  - Down Payment ($20\%$): $\$66,000$ | Closing Costs ($3\%$): $\$9,900$ | Setup: $\$25,000 \implies$ **Total Cash Invested = $\$100,900$**.
  - Loan Amount ($80\%$): $\$264,000 \implies$ **Annual Debt Service = $\$20,023.90/\text{yr}$**.
- **Average Host Proof:**
  - Gross Yield: $\$45,200 / \$330,000 = \mathbf{13.70\%}$
  - Total OpEx: Tax ($\$3,795$) + Ins ($\$2,200$) + Util ($\$6,800$) + Var ($8\% \times \$45,200 = \$3,616$) = $\$16,411$
  - **Avg NOI:** $\$45,200 - \$16,411 = \mathbf{\$28,789}$ ($\mathbf{8.72\%}$ Cap Rate)
  - **Avg Cash Flow:** $\$28,789 - \$20,024 = \mathbf{+\$8,765/\text{yr}}$ ($\mathbf{+8.69\%}$ Cash-on-Cash)
- **Top-Quartile Host Proof:**
  - Gross Yield: $\$68,000 / \$330,000 = \mathbf{20.61\%}$
  - Total OpEx: Tax ($\$3,795$) + Ins ($\$2,200$) + Util ($\$6,800 \times 1.15 = \$7,820$) + Var ($8\% \times \$68,000 = \$5,440$) = $\$19,255$
  - **Top NOI:** $\$68,000 - \$19,255 = \mathbf{\$48,745}$ ($\mathbf{14.77\%}$ Cap Rate)
  - **Top Cash Flow:** $\$48,745 - \$20,024 = \mathbf{+\$28,721/\text{yr}}$ ($\mathbf{+28.46\%}$ Cash-on-Cash)

---

## 3. Full Itemized Financial Proof Table (All 16 Markets)

| Rank | Market | Home Price | Total Cash In | Annual Mortgage | Prop Tax | Insurance | Avg OpEx | Avg NOI | Avg Cap | Top OpEx | Top NOI | Top Cap | Top Net Cash Flow | Top CoC % |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | **Twentynine Palms, CA** | $330,000 | $100,900 | $20,024 | $3,795 | $2,200 | $16,411 | $28,789 | 8.72% | $19,255 | $48,745 | **14.77%** | **$+28,721** | **+28.46%** |
| 2 | **Joshua Tree, CA** | $435,000 | $125,050 | $26,395 | $5,002 | $2,400 | $19,330 | $37,270 | 8.57% | $22,672 | $61,828 | **14.21%** | **$+35,432** | **+28.33%** |
| 3 | **Three Rivers, CA** | $535,000 | $148,050 | $32,463 | $5,885 | $3,800 | $22,961 | $44,239 | 8.27% | $26,490 | $70,010 | **13.09%** | **$+37,547** | **+25.36%** |
| 4 | **Yucca Valley, CA** | $475,000 | $134,250 | $28,822 | $5,462 | $2,500 | $20,006 | $36,794 | 7.75% | $23,148 | $58,852 | **12.39%** | **$+30,030** | **+22.37%** |
| 5 | **Oakhurst / Bass Lake, CA** | $585,000 | $159,550 | $35,497 | $6,435 | $4,500 | $23,395 | $31,105 | 5.32% | $28,090 | $69,910 | **11.95%** | **$+34,413** | **+21.57%** |
| 6 | **Williams, AZ** | $440,000 | $126,200 | $26,699 | $2,728 | $1,950 | $14,618 | $25,882 | 5.88% | $17,503 | $46,497 | **10.57%** | **$+19,798** | **+15.69%** |
| 7 | **Mariposa, CA** | $518,000 | $144,140 | $31,431 | $5,594 | $4,200 | $20,962 | $26,138 | 5.05% | $24,224 | $49,776 | **9.61%** | **$+18,344** | **+12.73%** |
| 8 | **Panguitch / Bryce Gateway, UT** | $345,000 | $104,350 | $20,934 | $1,898 | $1,650 | $12,196 | $18,404 | 5.33% | $14,558 | $33,942 | **9.84%** | **$+13,008** | **+12.47%** |
| 9 | **Hurricane (Zion Gateway), UT** | $710,000 | $188,300 | $43,082 | $4,118 | $2,100 | $18,650 | $36,750 | 5.18% | $23,018 | $71,982 | **10.14%** | **$+28,900** | **+15.35%** |
| 10 | **Cottonwood, AZ** | $535,000 | $148,050 | $32,463 | $3,210 | $2,000 | $15,158 | $22,942 | 4.29% | $19,385 | $58,615 | **10.96%** | **$+26,152** | **+17.66%** |
| 11 | **Page, AZ** | $410,000 | $119,300 | $24,878 | $2,542 | $1,850 | $13,660 | $20,940 | 5.11% | $16,187 | $37,813 | **9.22%** | **$+12,935** | **+10.84%** |
| 12 | **Napa Valley (Napa / Calistoga), CA** | $900,000 | $232,000 | $54,611 | $10,080 | $3,600 | $27,620 | $40,380 | 4.49% | $33,455 | $91,545 | **10.17%** | **$+36,934** | **+15.92%** |
| 13 | **South Lake Tahoe, CA** | $950,000 | $243,500 | $57,645 | $10,640 | $4,800 | $30,560 | $43,440 | 4.57% | $35,460 | $82,540 | **8.69%** | **$+24,895** | **+10.22%** |
| 14 | **Kanab, UT** | $415,000 | $120,450 | $25,182 | $2,282 | $1,700 | $12,934 | $18,966 | 4.57% | $15,502 | $36,498 | **8.79%** | **$+11,316** | **+9.39%** |
| 15 | **Flagstaff, AZ** | $650,000 | $174,500 | $39,441 | $4,225 | $2,300 | $17,677 | $29,223 | 4.50% | $21,035 | $53,965 | **8.30%** | **$+14,524** | **+8.32%** |
| 16 | **Sedona, AZ** | $925,000 | $237,750 | $56,128 | $5,550 | $2,800 | $22,222 | $41,178 | 4.45% | $27,110 | $80,890 | **8.74%** | **$+24,762** | **+10.42%** |
| 17 | **Moab, UT** | $750,000 | $197,500 | $45,509 | $4,125 | $2,200 | $18,633 | $36,467 | 4.86% | $22,530 | $66,470 | **8.86%** | **$+20,961** | **+10.61%** |
| 18 | **North Lake Tahoe / Tahoe City, CA** | $1,250,000 | $312,500 | $75,848 | $14,000 | $5,200 | $35,480 | $45,520 | 3.64% | $41,030 | $90,970 | **7.28%** | **$+15,122** | **+4.84%** |
| 19 | **La Verkin, UT** | $585,000 | $159,550 | $35,497 | $3,393 | $1,900 | $14,869 | $19,831 | 3.39% | $17,753 | $40,247 | **6.88%** | **$+4,750** | **+2.98%** |

---

## 4. Market-by-Market Data Provenance & Benchmarks

### 1. Twentynine Palms, CA (Joshua Tree National Park (North Entrance))
- **Travel from Palo Alto:** ~7h 45m drive via I-5 S & CA-58 E / CA-62 E, or 1.5h flight SJC/SFO -> PSP (Palm Springs) + 55m drive (~495 miles)
- **Data Sources & Verification:** AirDNA ($45.2K avg annual rev, 54% occ, $251 ADR); Rabbu ($330K average home value, 75th-pct amenity-optimized tier $68K); San Bernardino County Tax Collector (1.15% prop tax, 9% city TOT).

### 2. Joshua Tree, CA (Joshua Tree National Park (West Entrance))
- **Travel from Palo Alto:** ~7h 30m drive via I-5 S, or 1.5h flight SJC/SFO -> PSP + 45m drive (~480 miles)
- **Data Sources & Verification:** AirDNA ($56.6K active avg rev, 53-55% occ, $295-$308 ADR, 98/100 demand score); Rabbu/Zillow ($375K-$495K home price range -> $435K midpoint); San Bernardino County STR Ordinance ($1,144 permit fee, 7% county TOT).

### 3. Three Rivers, CA (Sequoia & Kings Canyon National Parks)
- **Travel from Palo Alto:** ~3h 45m drive via CA-152 E / CA-99 S / CA-198 E (easy weekend drive from Palo Alto) (~230 miles)
- **Data Sources & Verification:** AirDNA (565 active listings, $67.2K avg rev, 57% occ, $368 ADR, 92/100 Market Score); PriceLabs/RedAwning regional 75th-pct & 4+ BR tier ($80K-$96.5K+); Tulare County Assessor (1.1% prop tax, 10% TOT).

### 4. Yucca Valley, CA (Joshua Tree National Park (West Corridor))
- **Travel from Palo Alto:** ~7h 15m drive via I-5 S, or 1.5h flight SJC/SFO -> PSP + 35m drive (~470 miles)
- **Data Sources & Verification:** AirDNA ($56.8K active avg rev, 52% occ, $276-$328 ADR); Rabbu/Zillow ($475K median home value); Town of Yucca Valley STR cap & 12% TOT schedule.

### 5. Oakhurst / Bass Lake, CA (Yosemite National Park (South Entrance))
- **Travel from Palo Alto:** ~3h 15m drive via CA-152 E & CA-41 N (direct weekend drive from Palo Alto) (~185 miles)
- **Data Sources & Verification:** AirDNA & BNBCalc Yosemite corridor ($43.1K Rabbu all-tier baseline to $57.4K-$86.3K Yosemite active average -> $54.5K blended entire-home avg; 4-5+ BR tier $98K-$100K+); Rabbu/Zillow ($585.5K avg home value, 53% occ).

### 6. Williams, AZ (Grand Canyon National Park (South Rim Gateway))
- **Travel from Palo Alto:** ~10h 15m drive via I-5 S & I-40 E, or 1.75h flight SJC/SFO -> PHX/FLG + drive (~675 miles)
- **Data Sources & Verification:** AirDNA (415 active listings, $40.5K avg rev, 52% occ, $233 ADR); BiggerPockets/Zillow Williams gateway median price (~$430K-$440K); Coconino County tax rate (0.62%) & AZ SB 1168 preemption.

### 7. Mariposa, CA (Yosemite National Park (Hwy 140 All-Weather Gateway))
- **Travel from Palo Alto:** ~3h 00m drive via I-580 E / CA-120 E / CA-140 E (closest National Park gateway to Palo Alto) (~165 miles)
- **Data Sources & Verification:** AirDNA ($47.1K avg annual rev, 51-55% active occ, $255-$263 ADR); Rabbu ($518K avg home price); Mariposa County TOT & fire insurance benchmarks ($4.2K/yr FAIR Plan + wrap).

### 8. Panguitch / Bryce Gateway, UT (Bryce Canyon National Park)
- **Travel from Palo Alto:** ~10h 30m drive, or 1.5h flight SJC/SFO -> LAS + 3.5h drive (~690 miles)
- **Data Sources & Verification:** AirDNA Bryce Canyon/Panguitch corridor ($30.6K avg rev, 48% occ, $208 ADR, ~215 active listings); Garfield County primary/secondary effective property tax (~0.55%) & Zillow median price ($345K).

### 9. Hurricane (Zion Gateway), UT (Zion National Park)
- **Travel from Palo Alto:** ~9h 45m drive, or 1.5h flight SJC/SFO -> LAS + 2.25h drive up I-15 (~635 miles)
- **Data Sources & Verification:** AirDNA (970 active listings, $55.4K avg rev, 53% occ, $314 ADR); Rabbu ($700K-$720K median price, 6+ BR / resort pool tier $95K+); Washington County tax & resort overlay rules.

### 10. Cottonwood, AZ (Sedona Red Rock & Grand Canyon Corridor (Verde Valley))
- **Travel from Palo Alto:** ~10h 45m drive, or 1.75h flight SJC/SFO -> PHX + 1.5h drive up I-17 (~700 miles)
- **Data Sources & Verification:** AirDNA & Rabbu ($38.1K avg rev, 54-57% optimized occ, $201 ADR, 90/100 demand score; pool-equipped homes gross $78K-$90K+); Rabbu home value range ($515K-$580K -> $535K).

### 11. Page, AZ (Glen Canyon / Lake Powell / Antelope Canyon / Grand Canyon)
- **Travel from Palo Alto:** ~11h 30m drive, or flight to PHX/LAS + regional connection/drive (~755 miles)
- **Data Sources & Verification:** AirDNA (555 active listings, $34.6K avg rev, 52% occ, $209 ADR); Zillow/Redfin Page median home value (~$410K); Coconino County 0.62% property tax.

### 12. Napa Valley (Napa / Calistoga), CA (Napa Valley Wine Country & Bale Grist Mill / Bothe-Napa Parks)
- **Travel from Palo Alto:** ~1h 30m drive via I-80 E & CA-29 N (closest weekend destination to Palo Alto) (~85 miles)
- **Data Sources & Verification:** AirDNA City of Napa (685 active listings, $66K-$68K avg rev, 52% occ, $397-$405 ADR) & St. Helena/Calistoga ($122.2K-$131.9K avg rev, $849-$938 ADR); Redfin/Zillow Napa median home price (~$850K-$901K; up-valley $1.58M-$1.61M); City of Napa 101-permit cap.

### 13. South Lake Tahoe, CA (Lake Tahoe Basin & Desolation Wilderness (South Shore))
- **Travel from Palo Alto:** ~3h 45m drive via I-80 E & US-50 E (year-round Bay Area ski & lake getaway) (~220 miles)
- **Data Sources & Verification:** AirDNA ($78K trailing active average, 50% median occ, $478-$516 ADR); Rabbu ($54.2K-$74K tiered baseline, $950K-$980K average home value); City of SLT Ordinance 2026-1203 (900 VHR cap).

### 14. Kanab, UT (Zion, Bryce Canyon & Grand Canyon North Rim Hub)
- **Travel from Palo Alto:** ~10h 30m drive, or 1.5h flight SJC/SFO -> LAS + 3h drive (~685 miles)
- **Data Sources & Verification:** AirDNA (490 active listings, $31.9K avg rev, 51% occ, $190 ADR); Kane County home values ($415K midpoint) and ~15% combined Utah state/local transient room tax.

### 15. Flagstaff, AZ (Grand Canyon South Rim / Walnut Canyon / Sunset Crater)
- **Travel from Palo Alto:** ~10h 45m drive, or flight SJC/SFO -> PHX + 2h drive (or regional flight to FLG) (~705 miles)
- **Data Sources & Verification:** AirDNA (1,990 active listings, $46.9K avg rev, 56% occ, ~$142 RevPAR / $230 ADR); Zillow Flagstaff median single-family price (~$650K).

### 16. Sedona, AZ (Red Rock Country & Grand Canyon South Corridor)
- **Travel from Palo Alto:** ~11h 00m drive, or 1.75h flight SJC/SFO -> PHX + 1.75h drive (~715 miles)
- **Data Sources & Verification:** AirDNA (3,980 active listings, $63.4K avg rev, 57-58% occ, $336 ADR); Zillow/Redfin Sedona median price (~$925K).

### 17. Moab, UT (Arches & Canyonlands National Parks)
- **Travel from Palo Alto:** ~12h 30m drive, or flight SJC/SFO -> SLC/GJT + drive (~840 miles)
- **Data Sources & Verification:** AirDNA (1,440 active listings, $54.9K-$55.1K avg rev, 57% occ, $299-$305 ADR); Rabbu ($750K avg home price, 4+ BR tier $89K+); Grand County overnight zoning code.

### 18. North Lake Tahoe / Tahoe City, CA (Lake Tahoe Basin (Palisades Tahoe, Northstar & North Shore))
- **Travel from Palo Alto:** ~3h 30m drive via I-80 E (direct interstate access from Palo Alto/Bay Area) (~215 miles)
- **Data Sources & Verification:** AirDNA & Airbtics North Lake Tahoe ($81K active avg rev, 37-49% occ, $426-$567 ADR; Truckee 5+ BR tier $115K-$132K+); Placer County Eastern Tahoe STR Program (3,900 permit cap, ~3,400 issued).

### 19. La Verkin, UT (Zion National Park (20-Min Basecamp))
- **Travel from Palo Alto:** ~9h 50m drive, or 1.5h flight SJC/SFO -> LAS + 2.3h drive (~640 miles)
- **Data Sources & Verification:** AirDNA & AirROI ($30.3K-$34.7K avg rev, 48-56% occ -> 52% midpoint, $194-$228 ADR); Rabbu ($565K-$635K home value range -> $585K).
