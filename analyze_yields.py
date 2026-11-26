#!/usr/bin/env python3
"""
National Park Gateway STR (Airbnb) Yield & Cash-on-Cash Analyzer (Palo Alto Base)
Covers 16 premier National Park gateway markets across California, Utah, and Arizona.
Generates:
  - data/str_yield_rankings.csv
  - reports/MARKET_ANALYSIS_REPORT.md
  - reports/METHODOLOGY_AND_PROOF.md
  - dashboard/index.html
"""

import csv
import json
from pathlib import Path
from typing import Any, Dict, List

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "str_markets_ca_ut_az.json"
CSV_OUT = BASE_DIR / "data" / "str_yield_rankings.csv"
REPORT_OUT = BASE_DIR / "reports" / "MARKET_ANALYSIS_REPORT.md"
PROOF_OUT = BASE_DIR / "reports" / "METHODOLOGY_AND_PROOF.md"
DASHBOARD_OUT = BASE_DIR / "dashboard" / "index.html"

# Standard Financing & Acquisition Assumptions
DOWN_PAYMENT_PCT = 0.20
CLOSING_COSTS_PCT = 0.03
FURNISHING_AMENITY_BUDGET = 25000  # Hot tub, fire pit, design-forward setup
INTEREST_RATE = 0.065
LOAN_TERM_YEARS = 30
PLATFORM_CHANNEL_FEE_PCT = 0.03  # Airbnb host-only fee
TURNOVER_SUPPLY_BUFFER_PCT = 0.05  # Consumables & wear/tear not covered by guest cleaning fee
FULL_SERVICE_PM_FEE_PCT = 0.20  # Optional 3rd-party property manager


def annual_mortgage_payment(principal: float, annual_rate: float, years: int) -> float:
    if principal <= 0:
        return 0.0
    monthly_rate = annual_rate / 12.0
    n_payments = years * 12
    if monthly_rate == 0:
        return principal / years
    monthly_pmt = principal * (monthly_rate * (1 + monthly_rate) ** n_payments) / (
        (1 + monthly_rate) ** n_payments - 1
    )
    return monthly_pmt * 12.0


def evaluate_market(m: Dict[str, Any]) -> Dict[str, Any]:
    price = float(m["median_home_price"])
    avg_rev = float(m["avg_annual_revenue"])
    top_rev = float(m["top_quartile_revenue"])

    # Upfront cash invested
    down_payment = price * DOWN_PAYMENT_PCT
    closing_costs = price * CLOSING_COSTS_PCT
    total_cash_invested = down_payment + closing_costs + FURNISHING_AMENITY_BUDGET

    # Debt service
    loan_amount = price - down_payment
    annual_debt_service = annual_mortgage_payment(loan_amount, INTEREST_RATE, LOAN_TERM_YEARS)

    # Fixed annual expenses
    prop_tax = price * float(m["property_tax_rate"])
    insurance = float(m["annual_insurance"])
    utilities_maint = float(m["annual_utilities_maint"])
    fixed_opex = prop_tax + insurance + utilities_maint

    # 1) Average Host Scenario (Self-Managed)
    avg_var_opex = avg_rev * (PLATFORM_CHANNEL_FEE_PCT + TURNOVER_SUPPLY_BUFFER_PCT)
    avg_total_opex = fixed_opex + avg_var_opex
    avg_noi = avg_rev - avg_total_opex
    avg_gross_yield = (avg_rev / price) * 100.0
    avg_cap_rate = (avg_noi / price) * 100.0
    avg_cash_flow = avg_noi - annual_debt_service
    avg_coc_return = (avg_cash_flow / total_cash_invested) * 100.0

    # 2) Top-Quartile (75th Percentile / Amenity-Optimized Host, Self-Managed)
    top_var_opex = top_rev * (PLATFORM_CHANNEL_FEE_PCT + TURNOVER_SUPPLY_BUFFER_PCT)
    top_util_maint = utilities_maint * 1.15
    top_fixed_opex = prop_tax + insurance + top_util_maint
    top_total_opex = top_fixed_opex + top_var_opex
    top_noi = top_rev - top_total_opex
    top_gross_yield = (top_rev / price) * 100.0
    top_cap_rate = (top_noi / price) * 100.0
    top_cash_flow = top_noi - annual_debt_service
    top_coc_return = (top_cash_flow / total_cash_invested) * 100.0

    # 3) Top-Quartile with 20% Full-Service Property Management
    top_pm_noi = top_noi - (top_rev * FULL_SERVICE_PM_FEE_PCT)
    top_pm_cap_rate = (top_pm_noi / price) * 100.0
    top_pm_cash_flow = top_pm_noi - annual_debt_service
    top_pm_coc_return = (top_pm_cash_flow / total_cash_invested) * 100.0

    # Composite Investor Score (0-100) tailored for a Palo Alto / Bay Area Investor
    # Weighs: Avg Cap Rate (25%), Top-Quartile Cap Rate (25%), Gross Yield (20%),
    # Market Demand Score (15%), Regulatory & Palo Alto Drive Proximity Score (15%)
    cap_score = min(100.0, max(0.0, (avg_cap_rate / 10.0) * 100.0))
    top_cap_score = min(100.0, max(0.0, (top_cap_rate / 15.0) * 100.0))
    gross_score = min(100.0, max(0.0, (avg_gross_yield / 15.0) * 100.0))
    demand_score = float(m["market_demand_score"])
    reg_score = float(m["regulatory_score"])
    # Proximity bonus from Palo Alto (3 hrs = 100, 12.5 hrs = 52.5)
    prox_score = max(50.0, 100.0 - max(0.0, float(m["drive_from_palo_alto_hrs"]) - 3.0) * 5.0)
    reg_prox_blended = 0.60 * reg_score + 0.40 * prox_score

    composite_score = (
        0.25 * cap_score
        + 0.25 * top_cap_score
        + 0.20 * gross_score
        + 0.15 * demand_score
        + 0.15 * reg_prox_blended
    )

    result = dict(m)
    result.update(
        {
            "down_payment": round(down_payment, 2),
            "closing_costs": round(closing_costs, 2),
            "loan_amount": round(loan_amount, 2),
            "total_cash_invested": round(total_cash_invested, 2),
            "annual_debt_service": round(annual_debt_service, 2),
            "annual_property_tax": round(prop_tax, 2),
            "avg_var_opex": round(avg_var_opex, 2),
            "avg_gross_yield_pct": round(avg_gross_yield, 2),
            "avg_total_opex": round(avg_total_opex, 2),
            "avg_noi": round(avg_noi, 2),
            "avg_cap_rate_pct": round(avg_cap_rate, 2),
            "avg_annual_cash_flow": round(avg_cash_flow, 2),
            "avg_coc_return_pct": round(avg_coc_return, 2),
            "top_util_maint": round(top_util_maint, 2),
            "top_var_opex": round(top_var_opex, 2),
            "top_gross_yield_pct": round(top_gross_yield, 2),
            "top_total_opex": round(top_total_opex, 2),
            "top_noi": round(top_noi, 2),
            "top_cap_rate_pct": round(top_cap_rate, 2),
            "top_annual_cash_flow": round(top_cash_flow, 2),
            "top_coc_return_pct": round(top_coc_return, 2),
            "top_pm_cap_rate_pct": round(top_pm_cap_rate, 2),
            "top_pm_coc_return_pct": round(top_pm_coc_return, 2),
            "palo_alto_prox_score": round(prox_score, 1),
            "composite_investor_score": round(composite_score, 1),
        }
    )
    return result


def write_csv(rows: List[Dict[str, Any]]) -> None:
    CSV_OUT.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "rank",
        "market",
        "state",
        "national_park",
        "drive_from_palo_alto_hrs",
        "distance_from_palo_alto_mi",
        "median_home_price",
        "avg_annual_revenue",
        "top_quartile_revenue",
        "adr",
        "occupancy_rate",
        "avg_gross_yield_pct",
        "top_gross_yield_pct",
        "annual_property_tax",
        "annual_insurance",
        "annual_utilities_maint",
        "avg_var_opex",
        "avg_total_opex",
        "avg_noi",
        "avg_cap_rate_pct",
        "avg_coc_return_pct",
        "top_total_opex",
        "top_noi",
        "top_cap_rate_pct",
        "annual_debt_service",
        "total_cash_invested",
        "top_annual_cash_flow",
        "top_coc_return_pct",
        "top_pm_coc_return_pct",
        "regulatory_risk",
        "composite_investor_score",
    ]
    with CSV_OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for idx, r in enumerate(rows, start=1):
            row_copy = dict(r)
            row_copy["rank"] = idx
            writer.writerow(row_copy)


def generate_proof_document(rows: List[Dict[str, Any]]) -> None:
    PROOF_OUT.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Methodology, Data Provenance & Line-by-Line Mathematical Proof",
        "",
        "This document provides the complete mathematical formulas, expense assumptions, worked calculations, and underlying data sources (AirDNA, Rabbu, Zillow/Redfin, and county tax schedules) behind every figure in the 16-market National Park STR analysis.",
        "",
        "---",
        "",
        "## 1. Exact Mathematical Formulas Used in `analyze_yields.py`",
        "",
        "### A. Acquisition & Financing (Levered Cash-on-Cash Basis)",
        "- **Down Payment ($20\\%$):** $\\text{Down Payment} = \\text{Home Price} \\times 0.20$",
        "- **Loan Principal ($80\\%$ LTV):** $\\text{Loan Amount} = \\text{Home Price} \\times 0.80$",
        "- **Closing Costs ($3\\%$):** $\\text{Closing Costs} = \\text{Home Price} \\times 0.03$",
        "- **Upfront Furnishing & Amenity Upgrade Budget:** $\\$25,000$ flat reserve (covers hot tub installation, fire pit, outdoor living setup, and short-term rental furniture package).",
        "- **Total Initial Cash Invested:**",
        "  $$\\text{Total Cash Invested} = \\text{Down Payment} + \\text{Closing Costs} + \\$25,000$$",
        "- **Annual Mortgage Debt Service ($30$-Year Fixed at $6.50\\%$ APR):**",
        "  Using monthly interest rate $r = \\frac{0.065}{12} = 0.00541667$ and $n = 360$ months:",
        "  $$\\text{Annual Debt Service} = 12 \\times \\text{Loan Amount} \\times \\frac{r(1+r)^{360}}{(1+r)^{360}-1} \\approx \\text{Loan Amount} \\times 0.075848$$",
        "",
        "### B. Gross Rental Yield",
        "- **Average Host Gross Yield ($\\%$):** $\\frac{\\text{Average Annual Revenue}}{\\text{Median Home Price}} \\times 100$",
        "- **Top-Quartile (75th Pct) Gross Yield ($\\%$):** $\\frac{\\text{Top-Quartile Annual Revenue}}{\\text{Median Home Price}} \\times 100$",
        "  *(Note: Annual Revenue is related to ADR and Occupancy by $\\text{Annual Revenue} \\approx \\text{ADR} \\times 365 \\times \\text{Occupancy Rate}$, with minor variance depending on how platforms blend cleaning fees and seasonal peak rate weighting.)*",
        "",
        "### C. Operating Expenses (OpEx) & Net Operating Income (NOI)",
        "1. **County Property Tax:** $\\text{Home Price} \\times \\text{Local Effective Property Tax Rate}$",
        "   - *California:* $\\sim 1.08\\% - 1.15\\%$ (Prop 13 base $1.0\\%$ + local county assessments).",
        "   - *Arizona:* $\\sim 0.60\\% - 0.65\\%$ effective rate (Coconino & Yavapai Counties).",
        "   - *Utah:* $\\sim 0.55\\% - 0.58\\%$ effective rate (Washington, Grand, Kane & Garfield Counties).",
        "2. **Property & Wildfire/Hazard Insurance:** Market-specific annual quote ($\\$1,650 - \\$2,800/\\text{yr}$ in desert/mountain AZ & UT; $\\$3,800 - \\$4,500/\\text{yr}$ in high-fire-risk California Sierra Nevada foothills like Three Rivers, Mariposa, and Oakhurst where FAIR Plan + wrap coverage is required).",
        "3. **Utilities, High-Speed Internet/Starlink & Routine Maintenance:**",
        "   - Base estimate ($\\$6,200 - \\$8,800/\\text{yr}$) scaled by market climate (desert AC/pool heating or mountain snow/heating).",
        "   - For **Top-Quartile Hosts**, utilities & maintenance are increased by **$+15\\%$** ($\\text{Base} \\times 1.15$) to account for heavier guest turnover, pool heating, and hot tub operation.",
        "4. **Variable Operating Expenses ($8\\%$ of Gross Revenue):**",
        "   - **Platform/Channel Fee ($3\\%$):** Standard Airbnb host-only service fee.",
        "   - **Turnover Supply & Wear-and-Tear Buffer ($5\\%$):** While guests pay the direct cleaning fee at booking, top hosts spend $\\sim 5\\%$ of gross revenue on restocking coffee/consumables, linens replacement, and minor repairs.",
        "5. **Net Operating Income (NOI):**",
        "   $$\\text{NOI} = \\text{Annual Revenue} - (\\text{Property Tax} + \\text{Insurance} + \\text{Utilities/Maint} + \\text{Variable OpEx})$$",
        "",
        "### D. Unlevered Cap Rate & Levered Cash-on-Cash Return",
        "- **Unlevered Cap Rate ($\\%$):**",
        "  $$\\text{Cap Rate} = \\frac{\\text{NOI}}{\\text{Median Home Price}} \\times 100$$",
        "- **Net Annual Levered Cash Flow:**",
        "  $$\\text{Annual Cash Flow} = \\text{NOI} - \\text{Annual Debt Service}$$",
        "- **Levered Cash-on-Cash Return ($\\%$):**",
        "  $$\\text{Cash-on-Cash Return} = \\frac{\\text{Annual Cash Flow}}{\\text{Total Cash Invested}} \\times 100$$",
        "",
        "---",
        "",
        "## 2. Step-by-Step Worked Proof Examples",
        "",
        "### Worked Example 1: Three Rivers, CA (Sequoia NP Gateway — 3.75 hrs from Palo Alto)",
        "- **Inputs:** Median Home Price = $\\$535,000$ | Avg Revenue = $\\$67,200$ | Top-Quartile Revenue = $\\$96,500$ | Property Tax Rate = $1.10\\%$ | Insurance = $\\$3,800$ | Base Utilities/Maint = $\\$7,900$.",
        "- **Cash Invested & Debt Service:**",
        "  - Down Payment ($20\\%$): $\\$535,000 \\times 0.20 = \\$107,000$",
        "  - Closing Costs ($3\\%$): $\\$535,000 \\times 0.03 = \\$16,050$",
        "  - Setup/Amenity Budget: $\\$25,000$",
        "  - **Total Cash Invested:** $\\$107,000 + \\$16,050 + \\$25,000 = \\mathbf{\\$148,050}$",
        "  - Loan Amount ($80\\%$): $\\$428,000 \\implies$ **Annual Debt Service** ($6.5\\%$, $30$-yr) = $\\mathbf{\\$32,462.99/\\text{yr}}$ ($\\$2,705.25/\\text{mo}$).",
        "- **Average Host Proof:**",
        "  - Gross Yield: $\\$67,200 / \\$535,000 = \\mathbf{12.56\\%}$",
        "  - Fixed OpEx: Property Tax ($\\$5,885$) + Insurance ($\\$3,800$) + Utilities/Maint ($\\$7,900$) = $\\$17,585$",
        "  - Variable OpEx ($8\\%$ of $\\$67,200$): $\\$5,376$",
        "  - Total OpEx: $\\$17,585 + \\$5,376 = \\$22,961$",
        "  - **Avg NOI:** $\\$67,200 - \\$22,961 = \\mathbf{\\$44,239}$",
        "  - **Avg Cap Rate:** $\\$44,239 / \\$535,000 = \\mathbf{8.27\\%}$",
        "  - **Avg Cash Flow:** $\\$44,239 - \\$32,463 = \\mathbf{+\\$11,776/\\text{yr}}$ ($\\mathbf{+7.95\\%}$ Cash-on-Cash)",
        "- **Top-Quartile Host Proof:**",
        "  - Gross Yield: $\\$96,500 / \\$535,000 = \\mathbf{18.04\\%}$",
        "  - Fixed OpEx: Property Tax ($\\$5,885$) + Insurance ($\\$3,800$) + Utilities/Maint ($\\$7,900 \\times 1.15 = \\$9,085$) = $\\$18,770$",
        "  - Variable OpEx ($8\\%$ of $\\$96,500$): $\\$7,720$",
        "  - Total OpEx: $\\$18,770 + \\$7,720 = \\$26,490$",
        "  - **Top NOI:** $\\$96,500 - \\$26,490 = \\mathbf{\\$70,010}$",
        "  - **Top Cap Rate:** $\\$70,010 / \\$535,000 = \\mathbf{13.09\\%}$",
        "  - **Top Cash Flow:** $\\$70,010 - \\$32,463 = \\mathbf{+\\$37,547/\\text{yr}}$",
        "  - **Top Cash-on-Cash Return:** $\\$37,547 / \\$148,050 = \\mathbf{+25.36\\%}$",
        "",
        "### Worked Example 2: Twentynine Palms, CA (Joshua Tree North Gate — 7.75 hrs from Palo Alto)",
        "- **Inputs:** Median Home Price = $\\$330,000$ | Avg Revenue = $\\$45,200$ | Top-Quartile Revenue = $\\$68,000$ | Property Tax Rate = $1.15\\%$ | Insurance = $\\$2,200$ | Base Utilities/Maint = $\\$6,800$.",
        "- **Cash Invested & Debt Service:**",
        "  - Down Payment ($20\\%$): $\\$66,000$ | Closing Costs ($3\\%$): $\\$9,900$ | Setup: $\\$25,000 \\implies$ **Total Cash Invested = $\\$100,900$**.",
        "  - Loan Amount ($80\\%$): $\\$264,000 \\implies$ **Annual Debt Service = $\\$20,023.90/\\text{yr}$**.",
        "- **Average Host Proof:**",
        "  - Gross Yield: $\\$45,200 / \\$330,000 = \\mathbf{13.70\\%}$",
        "  - Total OpEx: Tax ($\\$3,795$) + Ins ($\\$2,200$) + Util ($\\$6,800$) + Var ($8\\% \\times \\$45,200 = \\$3,616$) = $\\$16,411$",
        "  - **Avg NOI:** $\\$45,200 - \\$16,411 = \\mathbf{\\$28,789}$ ($\\mathbf{8.72\\%}$ Cap Rate)",
        "  - **Avg Cash Flow:** $\\$28,789 - \\$20,024 = \\mathbf{+\\$8,765/\\text{yr}}$ ($\\mathbf{+8.69\\%}$ Cash-on-Cash)",
        "- **Top-Quartile Host Proof:**",
        "  - Gross Yield: $\\$68,000 / \\$330,000 = \\mathbf{20.61\\%}$",
        "  - Total OpEx: Tax ($\\$3,795$) + Ins ($\\$2,200$) + Util ($\\$6,800 \\times 1.15 = \\$7,820$) + Var ($8\\% \\times \\$68,000 = \\$5,440$) = $\\$19,255$",
        "  - **Top NOI:** $\\$68,000 - \\$19,255 = \\mathbf{\\$48,745}$ ($\\mathbf{14.77\\%}$ Cap Rate)",
        "  - **Top Cash Flow:** $\\$48,745 - \\$20,024 = \\mathbf{+\\$28,721/\\text{yr}}$ ($\\mathbf{+28.46\\%}$ Cash-on-Cash)",
        "",
        "---",
        "",
        "## 3. Full Itemized Financial Proof Table (All 16 Markets)",
        "",
        "| Rank | Market | Home Price | Total Cash In | Annual Mortgage | Prop Tax | Insurance | Avg OpEx | Avg NOI | Avg Cap | Top OpEx | Top NOI | Top Cap | Top Net Cash Flow | Top CoC % |",
        "| :---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]

    for idx, r in enumerate(rows, start=1):
        lines.append(
            f"| {idx} | **{r['market']}, {r['state']}** | ${r['median_home_price']:,.0f} | "
            f"${r['total_cash_invested']:,.0f} | ${r['annual_debt_service']:,.0f} | "
            f"${r['annual_property_tax']:,.0f} | ${r['annual_insurance']:,.0f} | "
            f"${r['avg_total_opex']:,.0f} | ${r['avg_noi']:,.0f} | {r['avg_cap_rate_pct']:.2f}% | "
            f"${r['top_total_opex']:,.0f} | ${r['top_noi']:,.0f} | **{r['top_cap_rate_pct']:.2f}%** | "
            f"**${r['top_annual_cash_flow']:+,.0f}** | **{r['top_coc_return_pct']:+.2f}%** |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 4. Market-by-Market Data Provenance & Benchmarks",
            "",
        ]
    )

    for idx, r in enumerate(rows, start=1):
        lines.extend(
            [
                f"### {idx}. {r['market']}, {r['state']} ({r['national_park']})",
                f"- **Travel from Palo Alto:** {r['travel_note_from_palo_alto']} (~{r['distance_from_palo_alto_mi']} miles)",
                f"- **Data Sources & Verification:** {r['data_sources']}",
                "",
            ]
        )

    PROOF_OUT.write_text("\n".join(lines), encoding="utf-8")


def generate_markdown_report(rows: List[Dict[str, Any]]) -> None:
    REPORT_OUT.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# National Park Gateway Airbnb (STR) Yield Analysis: CA, UT & AZ (Palo Alto Base)",
        "",
        "## Executive Summary",
        "",
        "This study evaluates **16 National Park gateway short-term rental (STR) markets** across **California, Utah, and Arizona**, calibrated specifically for an investor based in **Palo Alto, CA**. It compares home acquisition prices against trailing annual host revenues (both market-average 50th-percentile hosts and top-quartile 75th-percentile amenity-optimized hosts).",
        "",
        "- For the complete step-by-step mathematical derivations, itemized OpEx breakdown, and AirDNA/Rabbu/Assessor data provenance, see [METHODOLOGY_AND_PROOF.md](METHODOLOGY_AND_PROOF.md).",
        "",
        "---",
        "",
        "## Master Comparison Table (Saved Rankings — Palo Alto Drive Baseline)",
        "",
        "| Rank | Market | State | National Park Gateway | Drive (Palo Alto) | Median Home Price | Avg Annual Rev | Top-Quartile Rev | Avg Gross Yield | Top Gross Yield | Avg Cap Rate | Top Cap Rate | Top Cash-on-Cash | Reg Risk | Score |",
        "| :---: | :--- | :---: | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: |",
    ]

    for idx, r in enumerate(rows, start=1):
        lines.append(
            f"| {idx} | **{r['market']}** | {r['state']} | {r['national_park']} | "
            f"{r['drive_from_palo_alto_hrs']}h | ${r['median_home_price']:,.0f} | ${r['avg_annual_revenue']:,.0f} | ${r['top_quartile_revenue']:,.0f} | "
            f"{r['avg_gross_yield_pct']:.1f}% | {r['top_gross_yield_pct']:.1f}% | "
            f"{r['avg_cap_rate_pct']:.1f}% | **{r['top_cap_rate_pct']:.1f}%** | "
            f"**{r['top_coc_return_pct']:+.1f}%** | {r['regulatory_risk']} | **{r['composite_investor_score']:.1f}** |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## Top Tier Breakdown for a Palo Alto Investor",
            "",
            "### 1. Best Easy Weekend Drive from Palo Alto (3.0–3.75 Hours): **Three Rivers (Sequoia), Oakhurst & Mariposa (Yosemite)**",
            "- **Three Rivers, CA (Sequoia & Kings Canyon Gate — 3.75 hrs / 230 mi from Palo Alto):** ~$535,000 median home price | $67,200 avg revenue ($96,500 top-quartile) | **12.6% avg gross yield (18.0% top-quartile)** | **8.3% avg cap rate (13.1% top-quartile)** | **+25.4% top Cash-on-Cash return**.",
            "- **Oakhurst / Bass Lake, CA (Yosemite South Gate — 3.25 hrs / 185 mi from Palo Alto):** ~$585,000 median home price | $54,500 avg revenue, surging to **$98,000+ for 4–5+ bedroom family/group homes** (**12.0% top-quartile cap rate**, **+21.6% Cash-on-Cash**).",
            "- **Mariposa, CA (Yosemite All-Weather Hwy 140 Gate — 3.0 hrs / 165 mi from Palo Alto):** Closest National Park gateway to Palo Alto; ~$518,000 median price | $47,100 avg revenue ($74,000 top-quartile) | **9.6% top-quartile cap rate**.",
            "",
            "### 2. Highest Raw Percentage Yield in California (~7.5 Hours Drive or 1.5h Flight SJC/SFO to Palm Springs): **Twentynine Palms & Joshua Tree, CA**",
            "- **Twentynine Palms, CA:** ~$330,000 median home price | $45,200 avg revenue ($68,000 top-quartile) | **13.7% avg gross yield (20.6% top-quartile)** | **8.7% avg cap rate (14.8% top-quartile)** | **+28.5% top Cash-on-Cash**.",
            "- **Joshua Tree, CA:** ~$435,000 median home price | $56,600 avg revenue ($84,500 top-quartile) | **13.0% avg gross yield (19.4% top-quartile)** | **8.6% avg cap rate (14.2% top-quartile)** | **+28.3% top Cash-on-Cash**.",
            "",
            "### 3. Best Low-Regulation Out-of-State Plays (Direct Flights from SJC/SFO to PHX or LAS): **Williams & Cottonwood, AZ / Hurricane & Panguitch, UT**",
            "- **Williams, AZ (Grand Canyon South Rim):** ~$440,000 median price | $40,500 avg revenue ($64,000 top-quartile) | **10.6% top-quartile cap rate** | Protected by Arizona SB 1168 state preemption.",
            "- **Cottonwood, AZ (Verde Valley / Sedona Overflow):** ~$535,000 median price | Homes with pools/hot tubs jump to **$78,000/yr** (**11.0% top-quartile cap rate**).",
            "- **Hurricane, UT (Zion Gateway — 1.5h flight to LAS + 2.25h drive):** ~$710,000 median price | Large 5–6+ bedroom homes in approved resort overlays gross **$95,000+/yr** (**10.1% top-quartile cap rate**).",
            "",
            "---",
            "",
            "## Market-by-Market Regulatory, Travel & Amenity Playbook",
            "",
        ]
    )

    for idx, r in enumerate(rows, start=1):
        amenities = ", ".join(r["winning_amenities"])
        lines.extend(
            [
                f"### {idx}. {r['market']}, {r['state']} — *{r['national_park']}*",
                f"- **From Palo Alto:** {r['travel_note_from_palo_alto']} (~{r['distance_from_palo_alto_mi']} mi)",
                f"- **Market Stats:** {r['active_listings']:,} active listings | **ADR:** ${r['adr']} | **Occupancy:** {int(r['occupancy_rate']*100)}%",
                f"- **Purchase & Revenue:** ${r['median_home_price']:,.0f} median price | ${r['avg_annual_revenue']:,.0f} avg rev (${r['top_quartile_revenue']:,.0f} top-quartile)",
                f"- **Yields & Returns:** {r['avg_gross_yield_pct']:.1f}% avg gross yield ({r['top_gross_yield_pct']:.1f}% top) | {r['avg_cap_rate_pct']:.1f}% avg cap rate ({r['top_cap_rate_pct']:.1f}% top) | {r['top_coc_return_pct']:+.1f}% top-quartile Cash-on-Cash return",
                f"- **Data Provenance:** {r['data_sources']}",
                f"- **Regulatory Profile ({r['regulatory_risk']}):** {r['regulatory_notes']}",
                f"- **Winning Host Amenities:** {amenities}",
                "",
            ]
        )

    REPORT_OUT.write_text("\n".join(lines), encoding="utf-8")


def generate_dashboard_html(rows: List[Dict[str, Any]]) -> None:
    DASHBOARD_OUT.parent.mkdir(parents=True, exist_ok=True)
    markets_json = json.dumps(rows, indent=2)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>National Park STR (Airbnb) Yield Analyzer — Palo Alto Base</title>
  <style>
    :root {{
      --bg: #0f172a;
      --panel: #1e293b;
      --card: #334155;
      --text: #f8fafc;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --green: #4ade80;
      --amber: #fbbf24;
      --red: #f87171;
      --border: #334155;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      padding: 24px;
      line-height: 1.5;
    }}
    .container {{ max-width: 1440px; margin: 0 auto; }}
    h1 {{ margin: 0 0 8px; font-size: 1.85rem; }}
    .subtitle {{ color: var(--muted); margin-bottom: 24px; }}
    .controls {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 16px;
      background: var(--panel);
      padding: 20px;
      border-radius: 12px;
      border: 1px solid var(--border);
      margin-bottom: 24px;
    }}
    .control-group {{ display: flex; flex-direction: column; gap: 6px; }}
    .control-group label {{ font-size: 0.82rem; color: var(--muted); font-weight: 600; text-transform: uppercase; }}
    .control-group select, .control-group input {{
      background: var(--bg);
      color: var(--text);
      border: 1px solid var(--border);
      padding: 8px 12px;
      border-radius: 8px;
      font-size: 0.95rem;
    }}
    .kpi-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 16px;
      margin-bottom: 24px;
    }}
    .kpi-card {{
      background: var(--panel);
      padding: 18px;
      border-radius: 12px;
      border: 1px solid var(--border);
    }}
    .kpi-label {{ font-size: 0.8rem; color: var(--muted); text-transform: uppercase; }}
    .kpi-val {{ font-size: 1.5rem; font-weight: 700; color: var(--accent); margin-top: 4px; }}
    .kpi-sub {{ font-size: 0.85rem; color: var(--muted); margin-top: 4px; }}
    .table-wrap {{
      background: var(--panel);
      border-radius: 12px;
      border: 1px solid var(--border);
      overflow-x: auto;
    }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.88rem; }}
    th, td {{ padding: 12px 12px; text-align: left; border-bottom: 1px solid var(--border); }}
    th {{ background: rgba(15, 23, 42, 0.6); color: var(--muted); font-size: 0.76rem; text-transform: uppercase; white-space: nowrap; }}
    tr:hover {{ background: rgba(56, 189, 248, 0.06); }}
    .num {{ text-align: right; font-variant-numeric: tabular-nums; }}
    .badge {{
      display: inline-block;
      padding: 3px 8px;
      border-radius: 999px;
      font-size: 0.75rem;
      font-weight: 600;
    }}
    .badge-CA {{ background: rgba(56, 189, 248, 0.15); color: #38bdf8; }}
    .badge-UT {{ background: rgba(251, 191, 36, 0.15); color: #fbbf24; }}
    .badge-AZ {{ background: rgba(74, 222, 128, 0.15); color: #4ade80; }}
    .pos {{ color: var(--green); font-weight: 600; }}
    .neg {{ color: var(--red); font-weight: 600; }}
  </style>
</head>
<body>
  <div class="container">
    <h1>National Park Gateway Airbnb (STR) Yield Analyzer (Palo Alto Base)</h1>
    <div class="subtitle">Interactive Financial Underwriting & Proof Table Across California, Utah, and Arizona National Park Corridors</div>

    <div class="controls">
      <div class="control-group">
        <label for="stateFilter">Filter State</label>
        <select id="stateFilter">
          <option value="ALL">All States (CA, UT, AZ)</option>
          <option value="CA">California Only</option>
          <option value="AZ">Arizona Only</option>
          <option value="UT">Utah Only</option>
        </select>
      </div>
      <div class="control-group">
        <label for="hostTier">Host Performance Tier</label>
        <select id="hostTier">
          <option value="top">Top-Quartile Host (75th Pct / Optimized Amenities)</option>
          <option value="avg">Market Average Host (50th Pct Baseline)</option>
        </select>
      </div>
      <div class="control-group">
        <label for="downPct">Down Payment (%)</label>
        <input type="number" id="downPct" value="20" min="5" max="100" step="5" />
      </div>
      <div class="control-group">
        <label for="intRate">Mortgage Interest Rate (%)</label>
        <input type="number" id="intRate" value="6.5" min="2" max="12" step="0.25" />
      </div>
      <div class="control-group">
        <label for="pmFee">Property Mgmt Fee (%)</label>
        <select id="pmFee">
          <option value="0">0% (Self-Managed + Automated Locks/Cleaners)</option>
          <option value="10">10% (Co-Host / Hybrid)</option>
          <option value="20">20% (Full-Service Agency)</option>
        </select>
      </div>
      <div class="control-group">
        <label for="sortBy">Sort Markets By</label>
        <select id="sortBy">
          <option value="score">Composite Score (Palo Alto Base)</option>
          <option value="drive_asc">Closest Drive from Palo Alto</option>
          <option value="cap">Net Cap Rate (%)</option>
          <option value="coc">Cash-on-Cash Return (%)</option>
          <option value="gross">Gross Yield (%)</option>
          <option value="price_asc">Home Price (Low to High)</option>
        </select>
      </div>
    </div>

    <div class="kpi-grid" id="kpiGrid"></div>

    <div class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>Rank</th>
            <th>Market</th>
            <th>State</th>
            <th>National Park Gateway</th>
            <th class="num">Drive (Palo Alto)</th>
            <th class="num">Home Price</th>
            <th class="num">Annual Rev</th>
            <th class="num">Gross Yield</th>
            <th class="num">Total OpEx</th>
            <th class="num">Net NOI</th>
            <th class="num">Cap Rate</th>
            <th class="num">Debt Service</th>
            <th class="num">Net Cash Flow</th>
            <th class="num">Cash-on-Cash</th>
            <th>Reg Risk</th>
          </tr>
        </thead>
        <tbody id="marketTableBody"></tbody>
      </table>
    </div>
  </div>

  <script>
    const MARKETS = {markets_json};

    function calcMortgage(principal, annualRatePct, years = 30) {{
      if (principal <= 0) return 0;
      const r = (annualRatePct / 100) / 12;
      const n = years * 12;
      if (r === 0) return principal / years;
      return (principal * (r * Math.pow(1 + r, n)) / (Math.pow(1 + r, n) - 1)) * 12;
    }}

    function render() {{
      const stateFilter = document.getElementById('stateFilter').value;
      const tier = document.getElementById('hostTier').value;
      const downPct = parseFloat(document.getElementById('downPct').value) || 20;
      const intRate = parseFloat(document.getElementById('intRate').value) || 6.5;
      const pmFeePct = parseFloat(document.getElementById('pmFee').value) || 0;
      const sortBy = document.getElementById('sortBy').value;

      let computed = MARKETS.filter(m => stateFilter === 'ALL' || m.state === stateFilter).map(m => {{
        const price = m.median_home_price;
        const rev = tier === 'top' ? m.top_quartile_revenue : m.avg_annual_revenue;
        const downPayment = price * (downPct / 100);
        const closingCosts = price * 0.03;
        const setupBudget = 25000;
        const totalCash = downPayment + closingCosts + setupBudget;
        const loan = Math.max(0, price - downPayment);
        const debtService = calcMortgage(loan, intRate, 30);

        const propTax = price * m.property_tax_rate;
        const utilMaint = tier === 'top' ? m.annual_utilities_maint * 1.15 : m.annual_utilities_maint;
        const varOpex = rev * (0.03 + 0.05 + (pmFeePct / 100));
        const totalOpex = propTax + m.annual_insurance + utilMaint + varOpex;

        const noi = rev - totalOpex;
        const grossYield = (rev / price) * 100;
        const capRate = (noi / price) * 100;
        const cashFlow = noi - debtService;
        const coc = (cashFlow / totalCash) * 100;

        return {{
          ...m,
          rev,
          grossYield,
          totalOpex,
          noi,
          capRate,
          debtService,
          cashFlow,
          coc,
          totalCash
        }};
      }});

      computed.sort((a, b) => {{
        if (sortBy === 'drive_asc') return a.drive_from_palo_alto_hrs - b.drive_from_palo_alto_hrs;
        if (sortBy === 'cap') return b.capRate - a.capRate;
        if (sortBy === 'coc') return b.coc - a.coc;
        if (sortBy === 'gross') return b.grossYield - a.grossYield;
        if (sortBy === 'price_asc') return a.median_home_price - b.median_home_price;
        return b.composite_investor_score - a.composite_investor_score;
      }});

      const closest = [...computed].sort((a, b) => a.drive_from_palo_alto_hrs - b.drive_from_palo_alto_hrs)[0];
      const topCap = [...computed].sort((a, b) => b.capRate - a.capRate)[0];
      const topCoc = [...computed].sort((a, b) => b.coc - a.coc)[0];
      const topRev = [...computed].sort((a, b) => b.rev - a.rev)[0];

      document.getElementById('kpiGrid').innerHTML = `
        <div class="kpi-card">
          <div class="kpi-label">Closest to Palo Alto</div>
          <div class="kpi-val">${{closest.market}}, ${{closest.state}}</div>
          <div class="kpi-sub">${{closest.drive_from_palo_alto_hrs}}h drive (${{closest.distance_from_palo_alto_mi}} mi) • ${{closest.capRate.toFixed(1)}}% Cap</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Highest Cap Rate</div>
          <div class="kpi-val">${{topCap.market}}, ${{topCap.state}}</div>
          <div class="kpi-sub">${{topCap.capRate.toFixed(1)}}% Cap Rate (${{topCap.grossYield.toFixed(1)}}% Gross Yield)</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Highest Cash-on-Cash</div>
          <div class="kpi-val">${{topCoc.market}}, ${{topCoc.state}}</div>
          <div class="kpi-sub">${{topCoc.coc >= 0 ? '+' : ''}}${{topCoc.coc.toFixed(1)}}% CoC ($${{Math.round(topCoc.cashFlow).toLocaleString()}}/yr net)</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Highest Annual Revenue</div>
          <div class="kpi-val">${{topRev.market}}, ${{topRev.state}}</div>
          <div class="kpi-sub">$${{topRev.rev.toLocaleString()}}/yr projected revenue</div>
        </div>
      `;

      const tbody = document.getElementById('marketTableBody');
      tbody.innerHTML = computed.map((m, idx) => `
        <tr>
          <td><strong>#${{idx + 1}}</strong></td>
          <td><strong>${{m.market}}</strong></td>
          <td><span class="badge badge-${{m.state}}">${{m.state}}</span></td>
          <td>${{m.national_park}}</td>
          <td class="num">${{m.drive_from_palo_alto_hrs}}h (${{m.distance_from_palo_alto_mi}} mi)</td>
          <td class="num">$${{m.median_home_price.toLocaleString()}}</td>
          <td class="num">$${{m.rev.toLocaleString()}}</td>
          <td class="num">${{m.grossYield.toFixed(1)}}%</td>
          <td class="num">$${{Math.round(m.totalOpex).toLocaleString()}}</td>
          <td class="num">$${{Math.round(m.noi).toLocaleString()}}</td>
          <td class="num pos">${{m.capRate.toFixed(1)}}%</td>
          <td class="num">$${{Math.round(m.debtService).toLocaleString()}}</td>
          <td class="num ${{m.cashFlow >= 0 ? 'pos' : 'neg'}}">${{m.cashFlow >= 0 ? '+' : ''}}$${{Math.round(m.cashFlow).toLocaleString()}}</td>
          <td class="num ${{m.coc >= 0 ? 'pos' : 'neg'}}">${{m.coc >= 0 ? '+' : ''}}${{m.coc.toFixed(1)}}%</td>
          <td>${{m.regulatory_risk}}</td>
        </tr>
      `).join('');
    }}

    document.querySelectorAll('.controls select, .controls input').forEach(el => {{
      el.addEventListener('change', render);
      el.addEventListener('input', render);
    }});
    render();
  </script>
</body>
</html>
"""
    DASHBOARD_OUT.write_text(html, encoding="utf-8")


def main() -> None:
    raw_markets = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    evaluated = [evaluate_market(m) for m in raw_markets]
    evaluated.sort(key=lambda x: x["composite_investor_score"], reverse=True)

    write_csv(evaluated)
    generate_markdown_report(evaluated)
    generate_proof_document(evaluated)
    generate_dashboard_html(evaluated)

    print(f"Analyzed {len(evaluated)} National Park STR markets (Palo Alto baseline).")
    print(f"Exported CSV rankings -> {CSV_OUT}")
    print(f"Exported Markdown report -> {REPORT_OUT}")
    print(f"Exported Methodology & Proof -> {PROOF_OUT}")
    print(f"Exported Interactive HTML dashboard -> {DASHBOARD_OUT}")


if __name__ == "__main__":
    main()
