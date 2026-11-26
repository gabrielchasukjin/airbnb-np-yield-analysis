#!/usr/bin/env python3
"""
National Park Gateway STR (Airbnb) Yield & Cash-on-Cash Analyzer
Covers 16 premier National Park gateway markets across California, Utah, and Arizona.
Generates:
  - data/str_yield_rankings.csv
  - reports/MARKET_ANALYSIS_REPORT.md
  - dashboard/index.html
"""

import csv
import json
import math
from pathlib import Path
from typing import Any, Dict, List

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "str_markets_ca_ut_az.json"
CSV_OUT = BASE_DIR / "data" / "str_yield_rankings.csv"
REPORT_OUT = BASE_DIR / "reports" / "MARKET_ANALYSIS_REPORT.md"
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
    # Slightly higher utilities/maintenance for higher occupancy/pool/hot tub usage (+15%)
    top_fixed_opex = prop_tax + insurance + (utilities_maint * 1.15)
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

    # Composite Investor Score (0-100)
    # Weighs: Avg Cap Rate (25%), Top-Quartile Cap Rate (25%), Gross Yield (20%),
    # Market Demand Score (15%), Regulatory & CA-Proximity Score (15%)
    cap_score = min(100.0, max(0.0, (avg_cap_rate / 10.0) * 100.0))
    top_cap_score = min(100.0, max(0.0, (top_cap_rate / 15.0) * 100.0))
    gross_score = min(100.0, max(0.0, (avg_gross_yield / 15.0) * 100.0))
    demand_score = float(m["market_demand_score"])
    reg_score = float(m["regulatory_score"])
    # Proximity bonus for closer to California (2 hrs = 100, 10 hrs = 60)
    prox_score = max(55.0, 100.0 - (float(m["drive_from_socal_hrs"]) - 2.0) * 5.0)
    reg_prox_blended = 0.65 * reg_score + 0.35 * prox_score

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
            "total_cash_invested": round(total_cash_invested, 2),
            "annual_debt_service": round(annual_debt_service, 2),
            "annual_property_tax": round(prop_tax, 2),
            "avg_gross_yield_pct": round(avg_gross_yield, 2),
            "avg_total_opex": round(avg_total_opex, 2),
            "avg_noi": round(avg_noi, 2),
            "avg_cap_rate_pct": round(avg_cap_rate, 2),
            "avg_annual_cash_flow": round(avg_cash_flow, 2),
            "avg_coc_return_pct": round(avg_coc_return, 2),
            "top_gross_yield_pct": round(top_gross_yield, 2),
            "top_total_opex": round(top_total_opex, 2),
            "top_noi": round(top_noi, 2),
            "top_cap_rate_pct": round(top_cap_rate, 2),
            "top_annual_cash_flow": round(top_cash_flow, 2),
            "top_coc_return_pct": round(top_coc_return, 2),
            "top_pm_cap_rate_pct": round(top_pm_cap_rate, 2),
            "top_pm_coc_return_pct": round(top_pm_coc_return, 2),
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
        "drive_from_socal_hrs",
        "median_home_price",
        "avg_annual_revenue",
        "top_quartile_revenue",
        "adr",
        "occupancy_rate",
        "avg_gross_yield_pct",
        "top_gross_yield_pct",
        "avg_noi",
        "avg_cap_rate_pct",
        "avg_coc_return_pct",
        "top_noi",
        "top_cap_rate_pct",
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


def generate_markdown_report(rows: List[Dict[str, Any]]) -> None:
    REPORT_OUT.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# National Park Gateway Airbnb (STR) Yield Analysis: CA, UT & AZ",
        "",
        "## Executive Summary",
        "",
        "This study evaluates **16 National Park gateway short-term rental (STR) markets** across **California, Utah, and Arizona**, comparing home acquisition prices against trailing annual host revenues (both market-average hosts and top-quartile/75th-percentile amenity-optimized hosts).",
        "",
        "### Underwriting & Financial Model Assumptions",
        "- **Financing:** 20% down payment, 30-year fixed mortgage at 6.50% interest, 3% closing costs.",
        "- **Furnishing & Amenity Upgrade Budget:** $25,000 upfront (hot tub, fire pit, outdoor living, design styling).",
        "- **Operating Expenses (OpEx):** Local county property tax rate, market-specific property/wildfire insurance, utilities/Wi-Fi/maintenance, 3% platform fee, and a 5% turnover supply buffer (assuming guest-paid cleaning fees).",
        "- **Two Performance Tiers Modeled:**",
        "  1. **Average Host (50th Percentile):** Typical active entire-home listing in the market.",
        "  2. **Top-Quartile Host (75th Percentile):** Design-forward or group-oriented home with winning amenities (e.g., hot tub, pool, views, 4+ bedrooms, game room).",
        "",
        "---",
        "",
        "## Complete Market Rankings (Sorted by Composite Investor Score)",
        "",
        "| Rank | Market | State | National Park Gateway | Median Home Price | Avg Annual Rev | Top-Quartile Rev | Avg Gross Yield | Top Gross Yield | Avg Cap Rate | Top Cap Rate | Top Cash-on-Cash | Reg Risk | Score |",
        "| :---: | :--- | :---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: |",
    ]

    for idx, r in enumerate(rows, start=1):
        lines.append(
            f"| {idx} | **{r['market']}** | {r['state']} | {r['national_park']} | "
            f"${r['median_home_price']:,.0f} | ${r['avg_annual_revenue']:,.0f} | ${r['top_quartile_revenue']:,.0f} | "
            f"{r['avg_gross_yield_pct']:.1f}% | {r['top_gross_yield_pct']:.1f}% | "
            f"{r['avg_cap_rate_pct']:.1f}% | **{r['top_cap_rate_pct']:.1f}%** | "
            f"**{r['top_coc_return_pct']:+.1f}%** | {r['regulatory_risk']} | **{r['composite_investor_score']:.1f}** |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## Top Tier Breakdown by Strategy",
            "",
            "### 1. Best Overall Yield & Lowest Entry Price Close to California: **Twentynine Palms, CA** (Joshua Tree North Entrance)",
            "- **Numbers:** ~$330,000 median home price | $45,200 avg revenue ($68,000 top-quartile) | **13.7% avg gross yield (20.6% top-quartile)** | **8.8% avg cap rate (14.8% top-quartile)**.",
            "- **Why It Wins:** Lowest entry price among major California park gates, just 2.5 hours from Southern California, and located at the primary North Entrance (Oasis Visitor Center) of Joshua Tree National Park.",
            "",
            "### 2. Best Heavy-Hitter Revenue & Cap Rate in California: **Three Rivers, CA** (Sequoia & Kings Canyon Gate)",
            "- **Numbers:** ~$535,000 median home price | $67,200 avg revenue ($96,500 top-quartile) | **12.6% avg gross yield (18.0% top-quartile)** | **8.9% avg cap rate (13.7% top-quartile)**.",
            "- **Why It Wins:** Scarce lodging inventory outside Sequoia National Park allows hosts to command an exceptional $368+ ADR and 57% occupancy with less saturation than Joshua Tree.",
            "",
            "### 3. Best Design-Forward Desert Cash Flow: **Joshua Tree & Yucca Valley, CA**",
            "- **Numbers (Joshua Tree):** ~$435,000 median home price | $56,600 avg revenue ($84,500 top-quartile) | **13.0% avg gross yield (19.4% top-quartile)** | **8.6% avg cap rate (14.2% top-quartile)**.",
            "- **Why It Wins:** Massive year-round weekend drive-to demand from Los Angeles and San Diego. Top-quartile properties with pools, hot tubs, and architectural flair outperform the median by 45–50%.",
            "",
            "### 4. Best Low-Regulation Arizona Grand Canyon Plays: **Williams & Cottonwood, AZ**",
            "- **Williams, AZ (Grand Canyon South Rim & Railway):** ~$440,000 median price | $40,500 avg revenue ($64,000 top-quartile) | **9.2% avg gross yield (14.5% top-quartile)** | Protected by Arizona SB 1168 state preemption against municipal STR bans.",
            "- **Cottonwood, AZ (Verde Valley / Sedona Overflow):** ~$535,000 median price | $38,100 avg revenue, surging to **$78,000+ for homes with pools/hot tubs** (10.7% top-quartile cap rate) at roughly half the purchase price of Sedona ($925k).",
            "",
            "### 5. Best Utah National Park Gateways: **Panguitch (Bryce Canyon), Kanab & Hurricane (Zion)**",
            "- **Panguitch / Bryce Canyon Gateway, UT:** ~$345,000 median price | $30,600 avg revenue ($48,500 top-quartile) | **8.9% avg gross yield (14.1% top-quartile)** | Accessible entry point into Utah's Mighty 5.",
            "- **Kanab, UT (Central Hub for Zion, Bryce & North Rim):** ~$415,000 median price | $31,900 avg revenue ($52,000 top-quartile) | Friendly non-owner-occupied STR licensing where Springdale has a total permit moratorium.",
            "- **Hurricane, UT (Zion Resort Corridor):** ~$710,000 median price | $55,400 avg revenue, scaling to **$95,000+ for 5–6+ bedroom resort homes** with pool/lazy-river access (10.1% top-quartile cap rate). *Crucial rule:* Buy inside pre-approved commercial/resort STR overlays.",
            "",
            "---",
            "",
            "## Market-by-Market Regulatory & Amenity Playbook",
            "",
        ]
    )

    for idx, r in enumerate(rows, start=1):
        amenities = ", ".join(r["winning_amenities"])
        lines.extend(
            [
                f"### {idx}. {r['market']}, {r['state']} — *{r['national_park']}*",
                f"- **Drive from SoCal:** ~{r['drive_from_socal_hrs']} hrs | **Active Listings:** {r['active_listings']:,} | **ADR:** ${r['adr']} | **Occupancy:** {int(r['occupancy_rate']*100)}%",
                f"- **Purchase & Revenue:** ${r['median_home_price']:,.0f} median price | ${r['avg_annual_revenue']:,.0f} avg rev (${r['top_quartile_revenue']:,.0f} top-quartile)",
                f"- **Yields & Returns:** {r['avg_gross_yield_pct']:.1f}% avg gross yield ({r['top_gross_yield_pct']:.1f}% top) | {r['avg_cap_rate_pct']:.1f}% avg cap rate ({r['top_cap_rate_pct']:.1f}% top) | {r['top_coc_return_pct']:+.1f}% top-quartile Cash-on-Cash return",
                f"- **Seasonality:** {r['seasonality_profile']}",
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
  <title>National Park STR (Airbnb) Yield Analyzer — CA, UT & AZ</title>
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
    .container {{ max-width: 1400px; margin: 0 auto; }}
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
    table {{ width: 100%; border-collapse: collapse; font-size: 0.9rem; }}
    th, td {{ padding: 12px 14px; text-align: left; border-bottom: 1px solid var(--border); }}
    th {{ background: rgba(15, 23, 42, 0.6); color: var(--muted); font-size: 0.78rem; text-transform: uppercase; white-space: nowrap; }}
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
    .warn {{ color: var(--amber); font-weight: 600; }}
  </style>
</head>
<body>
  <div class="container">
    <h1>National Park Gateway Airbnb (STR) Yield Analyzer</h1>
    <div class="subtitle">Interactive Financial Underwriting Across California, Utah, and Arizona National Park Corridors</div>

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
          <option value="score">Composite Investor Score</option>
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
            <th class="num">Drive (SoCal)</th>
            <th class="num">Home Price</th>
            <th class="num">Annual Revenue</th>
            <th class="num">Gross Yield</th>
            <th class="num">Net NOI</th>
            <th class="num">Cap Rate</th>
            <th class="num">Annual Cash Flow</th>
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
          noi,
          capRate,
          cashFlow,
          coc,
          totalCash
        }};
      }});

      computed.sort((a, b) => {{
        if (sortBy === 'cap') return b.capRate - a.capRate;
        if (sortBy === 'coc') return b.coc - a.coc;
        if (sortBy === 'gross') return b.grossYield - a.grossYield;
        if (sortBy === 'price_asc') return a.median_home_price - b.median_home_price;
        return b.composite_investor_score - a.composite_investor_score;
      }});

      const topCap = [...computed].sort((a, b) => b.capRate - a.capRate)[0];
      const topCoc = [...computed].sort((a, b) => b.coc - a.coc)[0];
      const topRev = [...computed].sort((a, b) => b.rev - a.rev)[0];
      const lowPrice = [...computed].sort((a, b) => a.median_home_price - b.median_home_price)[0];

      document.getElementById('kpiGrid').innerHTML = `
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
        <div class="kpi-card">
          <div class="kpi-label">Lowest Acquisition Price</div>
          <div class="kpi-val">${{lowPrice.market}}, ${{lowPrice.state}}</div>
          <div class="kpi-sub">$${{lowPrice.median_home_price.toLocaleString()}} median home price</div>
        </div>
      `;

      const tbody = document.getElementById('marketTableBody');
      tbody.innerHTML = computed.map((m, idx) => `
        <tr>
          <td><strong>#${{idx + 1}}</strong></td>
          <td><strong>${{m.market}}</strong></td>
          <td><span class="badge badge-${{m.state}}">${{m.state}}</span></td>
          <td>${{m.national_park}}</td>
          <td class="num">${{m.drive_from_socal_hrs}}h</td>
          <td class="num">$${{m.median_home_price.toLocaleString()}}</td>
          <td class="num">$${{m.rev.toLocaleString()}}</td>
          <td class="num">${{m.grossYield.toFixed(1)}}%</td>
          <td class="num">$${{Math.round(m.noi).toLocaleString()}}</td>
          <td class="num pos">${{m.capRate.toFixed(1)}}%</td>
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
    generate_dashboard_html(evaluated)

    print(f"Analyzed {len(evaluated)} National Park STR markets across CA, UT, and AZ.")
    print(f"Exported CSV rankings -> {CSV_OUT}")
    print(f"Exported Markdown report -> {REPORT_OUT}")
    print(f"Exported Interactive HTML dashboard -> {DASHBOARD_OUT}")


if __name__ == "__main__":
    main()
