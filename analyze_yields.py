#!/usr/bin/env python3
"""
National Park & Premier California Gateway STR (Airbnb) Yield & Break-Even Distribution Analyzer (Palo Alto Base)
Covers 19 premier National Park and California destination gateway markets across California, Utah, and Arizona.
Computes full percentile distributions:
  - Bottom 15% Host (15th Percentile / P15 Un-Amenitized)
  - Average Host (50th Percentile / P50 Market Median)
  - Top-Quartile Host (75th Percentile / P75)
  - Top 15% Host (85th Percentile / P85 Design & Water-Amenity Optimized)
Generates:
  - data/str_yield_rankings.csv
  - reports/MARKET_ANALYSIS_REPORT.md
  - reports/METHODOLOGY_AND_PROOF.md
  - index.html + dashboard/index.html (chart dataset injected between WHISKER_DATA markers)

Two price bases are modelled for every tier:
  1. "median"   - every host tier is priced on the market median home (original method).
  2. "adjusted" - each tier is priced on the home it actually takes to earn that revenue
                  (tier price multiplier x median + tier setup CapEx), calibrated from the
                  Twentynine Palms live-listing case study.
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
INDEX_OUT = BASE_DIR / "index.html"

# Tier-adjusted acquisition basis (calibrated from reports/TWENTYNINE_PALMS_CASE_STUDY.md):
#   29 Palms median $330k; un-amenitized 3BR ~$295k (0.89x), 2BR in-town ~$245k (0.74x)
#   -> P15 0.85x; hot-tub 3BR ~$330k (1.00x) -> P50 1.00x; pool + spa 3BR ~$435k (1.32x) -> P85 1.30x.
#   Setup CapEx from the same case study: $10-15k rustic, $25k hot-tub tier, $30-35k pool tier.
TIER_PRICE_MULT = {"p15": 0.85, "p50": 1.00, "p75": 1.15, "p85": 1.30}
TIER_SETUP_CAPEX = {"p15": 12000, "p50": 20000, "p75": 25000, "p85": 30000}
TIER_UTIL_MULT = {"p15": 0.90, "p50": 1.00, "p75": 1.15, "p85": 1.20}

# National park grouping used by the whisker plot (ordered roughly by drive from Palo Alto)
PARK_GROUPS = {
    "napa-valley-ca": "Napa Valley",
    "mariposa-ca": "Yosemite",
    "oakhurst-yosemite-ca": "Yosemite",
    "north-lake-tahoe-ca": "Lake Tahoe",
    "south-lake-tahoe-ca": "Lake Tahoe",
    "three-rivers-ca": "Sequoia & Kings Canyon",
    "yucca-valley-ca": "Joshua Tree",
    "joshua-tree-ca": "Joshua Tree",
    "twentynine-palms-ca": "Joshua Tree",
    "hurricane-zion-ut": "Zion",
    "la-verkin-zion-ut": "Zion",
    "kanab-ut": "Zion",
    "williams-az": "Grand Canyon",
    "flagstaff-az": "Grand Canyon",
    "panguitch-bryce-ut": "Bryce Canyon",
    "cottonwood-az": "Sedona / Red Rock",
    "sedona-az": "Sedona / Red Rock",
    "page-az": "Lake Powell (Glen Canyon)",
    "moab-ut": "Arches & Canyonlands",
}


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


def evaluate_tier(
    price: float,
    rev: float,
    prop_tax: float,
    insurance: float,
    base_util: float,
    util_mult: float,
    annual_debt_service: float,
    total_cash_invested: float,
) -> Dict[str, float]:
    var_opex = rev * (PLATFORM_CHANNEL_FEE_PCT + TURNOVER_SUPPLY_BUFFER_PCT)
    util_maint = base_util * util_mult
    total_opex = prop_tax + insurance + util_maint + var_opex
    noi = rev - total_opex
    gross_yield = (rev / price) * 100.0
    gross_break_even_yrs = price / rev if rev > 0 else 99.9
    cap_rate = (noi / price) * 100.0
    net_noi_break_even_yrs = price / noi if noi > 0 else 99.9
    cash_flow = noi - annual_debt_service
    coc_return = (cash_flow / total_cash_invested) * 100.0
    cash_payback_yrs = total_cash_invested / cash_flow if cash_flow > 0 else 99.9
    return {
        "rev": round(rev, 2),
        "util_maint": round(util_maint, 2),
        "var_opex": round(var_opex, 2),
        "total_opex": round(total_opex, 2),
        "noi": round(noi, 2),
        "gross_yield_pct": round(gross_yield, 2),
        "gross_break_even_yrs": round(gross_break_even_yrs, 2),
        "cap_rate_pct": round(cap_rate, 2),
        "net_noi_break_even_yrs": round(net_noi_break_even_yrs, 2),
        "annual_cash_flow": round(cash_flow, 2),
        "coc_return_pct": round(coc_return, 2),
        "cash_payback_yrs": round(cash_payback_yrs, 2),
    }


def evaluate_tier_adjusted(m: Dict[str, Any], tier: str, rev: float) -> Dict[str, float]:
    """Price the tier on the home that earns this revenue: tier price + tier setup CapEx."""
    median = float(m["median_home_price"])
    mult = TIER_PRICE_MULT[tier]
    price = median * mult
    capex = TIER_SETUP_CAPEX[tier]
    basis = price + capex
    prop_tax = price * float(m["property_tax_rate"])
    insurance = float(m["annual_insurance"]) * mult
    util_maint = float(m["annual_utilities_maint"]) * TIER_UTIL_MULT[tier]
    var_opex = rev * (PLATFORM_CHANNEL_FEE_PCT + TURNOVER_SUPPLY_BUFFER_PCT)
    noi = rev - (prop_tax + insurance + util_maint + var_opex)
    debt = annual_mortgage_payment(price * (1 - DOWN_PAYMENT_PCT), INTEREST_RATE, LOAN_TERM_YEARS)
    cash_in = price * (DOWN_PAYMENT_PCT + CLOSING_COSTS_PCT) + capex
    cash_flow = noi - debt
    return {
        "price": round(price, 0),
        "basis": round(basis, 0),
        "noi": round(noi, 2),
        "gross_yrs": round(basis / rev, 2) if rev > 0 else 99.9,
        "net_yrs": round(basis / noi, 2) if noi > 0 else 99.9,
        "cap": round(noi / basis * 100.0, 2),
        "coc": round(cash_flow / cash_in * 100.0, 2),
    }


def evaluate_market(m: Dict[str, Any]) -> Dict[str, Any]:
    price = float(m["median_home_price"])
    p15_rev = float(m["bottom_15_revenue"])
    avg_rev = float(m["avg_annual_revenue"])
    top_rev = float(m["top_quartile_revenue"])
    p85_rev = float(m["top_15_revenue"])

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

    # Evaluate P15 (Bottom 15%), P50 (Average), P75 (Top-Quartile), and P85 (Top 15%)
    p15 = evaluate_tier(price, p15_rev, prop_tax, insurance, utilities_maint, 0.90, annual_debt_service, total_cash_invested)
    avg = evaluate_tier(price, avg_rev, prop_tax, insurance, utilities_maint, 1.00, annual_debt_service, total_cash_invested)
    top = evaluate_tier(price, top_rev, prop_tax, insurance, utilities_maint, 1.15, annual_debt_service, total_cash_invested)
    p85 = evaluate_tier(price, p85_rev, prop_tax, insurance, utilities_maint, 1.20, annual_debt_service, total_cash_invested)

    # Top-Quartile with 20% Full-Service Property Management
    top_pm_noi = top["noi"] - (top_rev * FULL_SERVICE_PM_FEE_PCT)
    top_pm_cap_rate = (top_pm_noi / price) * 100.0
    top_pm_cash_flow = top_pm_noi - annual_debt_service
    top_pm_coc_return = (top_pm_cash_flow / total_cash_invested) * 100.0

    # Composite Investor Score (0-100) tailored for a Palo Alto / Bay Area Investor
    cap_score = min(100.0, max(0.0, (avg["cap_rate_pct"] / 10.0) * 100.0))
    top_cap_score = min(100.0, max(0.0, (top["cap_rate_pct"] / 15.0) * 100.0))
    gross_score = min(100.0, max(0.0, (avg["gross_yield_pct"] / 15.0) * 100.0))
    demand_score = float(m["market_demand_score"])
    reg_score = float(m["regulatory_score"])
    prox_score = max(50.0, 100.0 - max(0.0, float(m["drive_from_palo_alto_hrs"]) - 3.0) * 5.0)
    reg_prox_blended = 0.60 * reg_score + 0.40 * prox_score

    composite_score = (
        0.25 * cap_score
        + 0.25 * top_cap_score
        + 0.20 * gross_score
        + 0.15 * demand_score
        + 0.15 * reg_prox_blended
    )

    adj = {
        "p15": evaluate_tier_adjusted(m, "p15", p15_rev),
        "p50": evaluate_tier_adjusted(m, "p50", avg_rev),
        "p75": evaluate_tier_adjusted(m, "p75", top_rev),
        "p85": evaluate_tier_adjusted(m, "p85", p85_rev),
    }

    result = dict(m)
    result["park_group"] = PARK_GROUPS.get(m["id"], m["national_park"])
    for tier, vals in adj.items():
        for k, v in vals.items():
            result[f"adj_{tier}_{k}"] = v
    result.update(
        {
            "down_payment": round(down_payment, 2),
            "closing_costs": round(closing_costs, 2),
            "loan_amount": round(loan_amount, 2),
            "total_cash_invested": round(total_cash_invested, 2),
            "annual_debt_service": round(annual_debt_service, 2),
            "annual_property_tax": round(prop_tax, 2),
            # Bottom 15% (P15)
            "p15_gross_yield_pct": p15["gross_yield_pct"],
            "p15_gross_break_even_yrs": p15["gross_break_even_yrs"],
            "p15_total_opex": p15["total_opex"],
            "p15_noi": p15["noi"],
            "p15_cap_rate_pct": p15["cap_rate_pct"],
            "p15_net_noi_break_even_yrs": p15["net_noi_break_even_yrs"],
            "p15_annual_cash_flow": p15["annual_cash_flow"],
            "p15_coc_return_pct": p15["coc_return_pct"],
            # Average (P50)
            "avg_var_opex": avg["var_opex"],
            "avg_gross_yield_pct": avg["gross_yield_pct"],
            "avg_gross_break_even_yrs": avg["gross_break_even_yrs"],
            "avg_total_opex": avg["total_opex"],
            "avg_noi": avg["noi"],
            "avg_cap_rate_pct": avg["cap_rate_pct"],
            "avg_net_noi_break_even_yrs": avg["net_noi_break_even_yrs"],
            "avg_annual_cash_flow": avg["annual_cash_flow"],
            "avg_coc_return_pct": avg["coc_return_pct"],
            "avg_cash_payback_yrs": avg["cash_payback_yrs"],
            # Top-Quartile (P75)
            "top_util_maint": top["util_maint"],
            "top_var_opex": top["var_opex"],
            "top_gross_yield_pct": top["gross_yield_pct"],
            "top_gross_break_even_yrs": top["gross_break_even_yrs"],
            "top_total_opex": top["total_opex"],
            "top_noi": top["noi"],
            "top_cap_rate_pct": top["cap_rate_pct"],
            "top_net_noi_break_even_yrs": top["net_noi_break_even_yrs"],
            "top_annual_cash_flow": top["annual_cash_flow"],
            "top_coc_return_pct": top["coc_return_pct"],
            "top_cash_payback_yrs": top["cash_payback_yrs"],
            "top_pm_cap_rate_pct": round(top_pm_cap_rate, 2),
            "top_pm_coc_return_pct": round(top_pm_coc_return, 2),
            # Top 15% (P85)
            "p85_gross_yield_pct": p85["gross_yield_pct"],
            "p85_gross_break_even_yrs": p85["gross_break_even_yrs"],
            "p85_total_opex": p85["total_opex"],
            "p85_noi": p85["noi"],
            "p85_cap_rate_pct": p85["cap_rate_pct"],
            "p85_net_noi_break_even_yrs": p85["net_noi_break_even_yrs"],
            "p85_annual_cash_flow": p85["annual_cash_flow"],
            "p85_coc_return_pct": p85["coc_return_pct"],
            "p85_cash_payback_yrs": p85["cash_payback_yrs"],
            # Scores
            "palo_alto_prox_score": round(prox_score, 1),
            "composite_investor_score": round(composite_score, 1),
        }
    )
    return result


def adjusted_table_lines(rows: List[Dict[str, Any]]) -> List[str]:
    """Tier-adjusted break-even table: each tier priced on the home that earns its revenue."""
    lines = [
        "",
        "---",
        "",
        "## Tier-Adjusted Price Basis (each host tier priced on the home it actually takes)",
        "",
        "Top-15% revenue comes from pool/spa homes that cost more than the market median, and bottom-15% revenue from cheaper, un-amenitized homes. "
        f"Here each tier's all-in basis = median price x tier multiplier (P15 {TIER_PRICE_MULT['p15']:.2f}x, P50 {TIER_PRICE_MULT['p50']:.2f}x, P85 {TIER_PRICE_MULT['p85']:.2f}x) "
        f"+ setup CapEx (P15 ${TIER_SETUP_CAPEX['p15']:,}, P50 ${TIER_SETUP_CAPEX['p50']:,}, P85 ${TIER_SETUP_CAPEX['p85']:,}), calibrated from the Twentynine Palms case study. "
        "Property tax, insurance and the mortgage scale with the tier price.",
        "",
        "| Rank | Market | Park | P85 All-In | P50 All-In | P15 All-In | **Top 15% Gross / Net Yrs** | **Avg Gross / Net Yrs** | **Bot 15% Gross / Net Yrs** | Top 15% Cap / CoC | Avg Cap / CoC |",
        "| :---: | :--- | :--- | ---: | ---: | ---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    ranked = sorted(rows, key=lambda r: r["adj_p85_net_yrs"])
    for idx, r in enumerate(ranked, start=1):
        lines.append(
            f"| {idx} | **{r['market']}**, {r['state']} | {r['park_group']} | "
            f"${r['adj_p85_basis']:,.0f} | ${r['adj_p50_basis']:,.0f} | ${r['adj_p15_basis']:,.0f} | "
            f"**{r['adj_p85_gross_yrs']:.2f}y / {r['adj_p85_net_yrs']:.2f}y** | "
            f"{r['adj_p50_gross_yrs']:.2f}y / {r['adj_p50_net_yrs']:.2f}y | "
            f"{r['adj_p15_gross_yrs']:.2f}y / {r['adj_p15_net_yrs']:.2f}y | "
            f"{r['adj_p85_cap']:.1f}% / {r['adj_p85_coc']:+.1f}% | {r['adj_p50_cap']:.1f}% / {r['adj_p50_coc']:+.1f}% |"
        )
    return lines


def chart_record(r: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "id": r["id"],
        "market": r["market"],
        "state": r["state"],
        "park": r["park_group"],
        "gate": r["national_park"],
        "drive": r["drive_from_palo_alto_hrs"],
        "price": r["median_home_price"],
        "reg": r["regulatory_risk"],
        "regScore": r["regulatory_score"],
        "rev": {"p85": r["top_15_revenue"], "p75": r["top_quartile_revenue"], "p50": r["avg_annual_revenue"], "p15": r["bottom_15_revenue"]},
        "median": {
            "basis": {t: r["median_home_price"] for t in ("p85", "p75", "p50", "p15")},
            "gross": {"p85": r["p85_gross_break_even_yrs"], "p75": r["top_gross_break_even_yrs"], "p50": r["avg_gross_break_even_yrs"], "p15": r["p15_gross_break_even_yrs"]},
            "net": {"p85": r["p85_net_noi_break_even_yrs"], "p75": r["top_net_noi_break_even_yrs"], "p50": r["avg_net_noi_break_even_yrs"], "p15": r["p15_net_noi_break_even_yrs"]},
            "cap": {"p85": r["p85_cap_rate_pct"], "p50": r["avg_cap_rate_pct"], "p15": r["p15_cap_rate_pct"]},
            "coc": {"p85": r["p85_coc_return_pct"], "p50": r["avg_coc_return_pct"], "p15": r["p15_coc_return_pct"]},
        },
        "adjusted": {
            "basis": {t: r[f"adj_{t}_basis"] for t in ("p85", "p75", "p50", "p15")},
            "gross": {t: r[f"adj_{t}_gross_yrs"] for t in ("p85", "p75", "p50", "p15")},
            "net": {t: r[f"adj_{t}_net_yrs"] for t in ("p85", "p75", "p50", "p15")},
            "cap": {t: r[f"adj_{t}_cap"] for t in ("p85", "p50", "p15")},
            "coc": {t: r[f"adj_{t}_coc"] for t in ("p85", "p50", "p15")},
        },
    }


def inject_chart_data(rows: List[Dict[str, Any]]) -> None:
    """Write the chart dataset into index.html (between markers) and mirror to dashboard/."""
    begin, end = "/* WHISKER_DATA:BEGIN */", "/* WHISKER_DATA:END */"
    html = INDEX_OUT.read_text(encoding="utf-8")
    if begin not in html or end not in html:
        print("index.html has no WHISKER_DATA markers; skipping chart injection.")
        return
    payload = "const WHISKER_DATA = " + json.dumps([chart_record(r) for r in rows], separators=(",", ":")) + ";"
    head, rest = html.split(begin, 1)
    _, tail = rest.split(end, 1)
    html = head + begin + "\n    " + payload + "\n    " + end + tail
    INDEX_OUT.write_text(html, encoding="utf-8")
    DASHBOARD_OUT.parent.mkdir(parents=True, exist_ok=True)
    DASHBOARD_OUT.write_text(html, encoding="utf-8")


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
        "bottom_15_revenue",
        "avg_annual_revenue",
        "top_quartile_revenue",
        "top_15_revenue",
        "adr",
        "occupancy_rate",
        "p15_gross_yield_pct",
        "avg_gross_yield_pct",
        "top_gross_yield_pct",
        "p85_gross_yield_pct",
        "p15_gross_break_even_yrs",
        "avg_gross_break_even_yrs",
        "top_gross_break_even_yrs",
        "p85_gross_break_even_yrs",
        "p15_cap_rate_pct",
        "avg_cap_rate_pct",
        "top_cap_rate_pct",
        "p85_cap_rate_pct",
        "p15_net_noi_break_even_yrs",
        "avg_net_noi_break_even_yrs",
        "top_net_noi_break_even_yrs",
        "p85_net_noi_break_even_yrs",
        "p15_coc_return_pct",
        "avg_coc_return_pct",
        "top_coc_return_pct",
        "p85_coc_return_pct",
        "park_group",
        "adj_p85_basis",
        "adj_p50_basis",
        "adj_p15_basis",
        "adj_p85_gross_yrs",
        "adj_p50_gross_yrs",
        "adj_p15_gross_yrs",
        "adj_p85_net_yrs",
        "adj_p50_net_yrs",
        "adj_p15_net_yrs",
        "adj_p85_cap",
        "adj_p50_cap",
        "adj_p15_cap",
        "adj_p85_coc",
        "adj_p50_coc",
        "adj_p15_coc",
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
        "# Methodology, Data Provenance & Line-by-Line Mathematical Proof (P15 / P50 / P75 / P85)",
        "",
        "This document provides the complete mathematical formulas, percentile revenue distributions, expense assumptions, worked calculations, and underlying data sources (AirDNA, Rabbu, Zillow/Redfin, and county tax schedules) behind every figure in the 19-market National Park & California Gateway STR analysis.",
        "",
        "---",
        "",
        "## 1. Exact Mathematical Formulas & Percentile Tiers Used in `analyze_yields.py`",
        "",
        "### A. Four Host Performance Percentile Tiers",
        "- **Bottom 15% Host ($P_{15}$ / 15th Percentile):** Un-amenitized, dated interior, no pool/hot tub, passive calendar pricing. Utilities/Maint scaled at $0.90\\times$ baseline due to lower occupancy.",
        "- **Average Host ($P_{50}$ / 50th Percentile):** Market-median whole-home listing. Utilities/Maint at $1.00\\times$ baseline.",
        "- **Top-Quartile Host ($P_{75}$ / 75th Percentile):** Amenity-optimized host (hot tub, fire pit, modern design). Utilities/Maint at $1.15\\times$ baseline.",
        "- **Top 15% Host ($P_{85}$ / 85th Percentile):** Category-killer architectural sanctuary with heated pool/spa, view framing, and dynamic pricing. Utilities/Maint at $1.20\\times$ baseline.",
        "",
        "### B. Years Until Money Back (Break-Even Horizon Equations)",
        "1. **Gross Break-Even Years ($\\text{Price} \\div \\text{Revenue}$):**",
        "   $$\\text{Gross Break-Even (Yrs)} = \\frac{\\text{Median Home Price}}{\\text{Annual Gross Revenue}}$$",
        "2. **Net NOI Break-Even Years ($\\text{Price} \\div \\text{Net NOI}$):**",
        "   $$\\text{Net NOI Break-Even (Yrs)} = \\frac{\\text{Median Home Price}}{\\text{Net Operating Income (NOI)}}$$",
        "3. **Levered Upfront Cash-In Payback Years ($\\text{Total Cash In} \\div \\text{Net Cash Flow}$):**",
        "   $$\\text{Cash Payback (Yrs)} = \\frac{\\text{Down Payment (20\\%)} + \\text{Closing (3\\%)} + \\$25,000}{\\text{NOI} - \\text{Annual Debt Service}}$$",
        "",
        "---",
        "",
        "## 2. Full 19-Market Break-Even Distribution Table (Top 15% vs. Average vs. Bottom 15%)",
        "",
        "| Rank | Market | Home Price | P85 Rev (Top 15%) | P50 Rev (Avg) | P15 Rev (Bot 15%) | **Top 15% Gross / Net Yrs** | **Avg (P50) Gross / Net Yrs** | **Bot 15% Gross / Net Yrs** | Top 15% Cap | Avg Cap | Bot 15% Cap |",
        "| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: | :---: | ---: | ---: | ---: |",
    ]

    for idx, r in enumerate(rows, start=1):
        lines.append(
            f"| {idx} | **{r['market']}, {r['state']}** | ${r['median_home_price']:,.0f} | "
            f"${r['top_15_revenue']:,.0f} | ${r['avg_annual_revenue']:,.0f} | ${r['bottom_15_revenue']:,.0f} | "
            f"**{r['p85_gross_break_even_yrs']:.2f}y / {r['p85_net_noi_break_even_yrs']:.2f}y** | "
            f"{r['avg_gross_break_even_yrs']:.2f}y / {r['avg_net_noi_break_even_yrs']:.2f}y | "
            f"{r['p15_gross_break_even_yrs']:.2f}y / {r['p15_net_noi_break_even_yrs']:.2f}y | "
            f"**{r['p85_cap_rate_pct']:.1f}%** | {r['avg_cap_rate_pct']:.1f}% | {r['p15_cap_rate_pct']:.1f}% |"
        )

    lines += adjusted_table_lines(rows)
    PROOF_OUT.write_text("\n".join(lines), encoding="utf-8")


def generate_markdown_report(rows: List[Dict[str, Any]]) -> None:
    REPORT_OUT.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# National Park & California Gateway Airbnb (STR) Yield & Break-Even Distribution Report (Palo Alto Base)",
        "",
        "## Executive Summary: Years Until Money Back Across All 19 Markets (Top 15% vs. Average vs. Bottom 15%)",
        "",
        "This study evaluates **19 National Park and California destination gateway short-term rental (STR) markets** across **California, Utah, and Arizona**, calibrated from **Palo Alto, CA**. In addition to average ($P_{50}$) and top-quartile ($P_{75}$) yields, we model the full **Whisker Distribution** of **Years Until Money Back** across:",
        "- **Top 15% Hosts ($P_{85}$):** Design-forward properties with heated pools, hot tubs, and landscape framing.",
        "- **Average Hosts ($P_{50}$):** Standard median whole-home Airbnbs.",
        "- **Bottom 15% Hosts ($P_{15}$):** Un-amenitized commodity homes without water or outdoor hospitality features.",
        "",
        "---",
        "",
        "## Master Percentile & Break-Even Comparison Table (19 Markets)",
        "",
        "| Rank | Market | State | Gateway | Drive | Home Price | Top 15% (P85) Gross / Net Yrs | Average (P50) Gross / Net Yrs | Bottom 15% (P15) Gross / Net Yrs | Top 15% Cap / CoC | Avg Cap / CoC | Bot 15% Cap / CoC |",
        "| :---: | :--- | :---: | :--- | :---: | ---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]

    for idx, r in enumerate(rows, start=1):
        lines.append(
            f"| {idx} | **{r['market']}** | {r['state']} | {r['national_park']} | "
            f"{r['drive_from_palo_alto_hrs']}h | ${r['median_home_price']:,.0f} | "
            f"**{r['p85_gross_break_even_yrs']:.2f}y / {r['p85_net_noi_break_even_yrs']:.2f}y** | "
            f"{r['avg_gross_break_even_yrs']:.2f}y / {r['avg_net_noi_break_even_yrs']:.2f}y | "
            f"{r['p15_gross_break_even_yrs']:.2f}y / {r['p15_net_noi_break_even_yrs']:.2f}y | "
            f"**{r['p85_cap_rate_pct']:.1f}% / {r['p85_coc_return_pct']:+.1f}%** | "
            f"{r['avg_cap_rate_pct']:.1f}% / {r['avg_coc_return_pct']:+.1f}% | "
            f"{r['p15_cap_rate_pct']:.1f}% / {r['p15_coc_return_pct']:+.1f}% |"
        )

    lines += adjusted_table_lines(rows)
    REPORT_OUT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    raw_markets = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    evaluated = [evaluate_market(m) for m in raw_markets]
    # Sort by Top-Quartile Cap Rate descending (matching Figure 01 default sort)
    evaluated.sort(key=lambda x: x["top_cap_rate_pct"], reverse=True)

    write_csv(evaluated)
    generate_markdown_report(evaluated)
    generate_proof_document(evaluated)
    inject_chart_data(evaluated)

    print(f"Analyzed {len(evaluated)} National Park STR markets across P15, P50, P75, and P85 tiers.")
    for idx, r in enumerate(evaluated, start=1):
        print(
            f"{idx:2d}. {r['market']:28s} ({r['state']}) | Price: ${r['median_home_price']:>9,.0f} | "
            f"Gross Yrs [P85: {r['p85_gross_break_even_yrs']:4.2f}y | P50: {r['avg_gross_break_even_yrs']:5.2f}y | P15: {r['p15_gross_break_even_yrs']:5.2f}y] | "
            f"Net NOI Yrs [P85: {r['p85_net_noi_break_even_yrs']:4.2f}y | P50: {r['avg_net_noi_break_even_yrs']:5.2f}y | P15: {r['p15_net_noi_break_even_yrs']:5.2f}y]"
        )


if __name__ == "__main__":
    main()
