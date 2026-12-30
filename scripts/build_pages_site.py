#!/usr/bin/env python3
"""
Deterministic Static Portal Builder for https://ahmedheshamc.github.io/b2b-ai-roi-benchmarks-2026/

Generates:
  - .nojekyll      (disables default white Jekyll theme so dark-slate index.html serves natively)
  - index.html     (executive dark-slate B2B Benchmarks & Interactive Calculators Hub matching the
                    exact visual identity and per-domain accent hex codes of all 7 B2B domains)
  - 404.html       (noindex, nofollow dark-slate 404 page)
  - og-card.png    (1200x630 dark-slate OpenGraph preview card)

100% Zero external dependencies/CDNs/trackers, 0 innerHTML/eval, 0px horizontal overflow at 320px/390px/1440px.
"""
from __future__ import annotations

import csv
import html
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BENCH_DIR = REPO_ROOT / "benchmarks"
PAGES_URL = "https://ahmedheshamc.github.io/b2b-ai-roi-benchmarks-2026/"
REPO_URL = "https://github.com/AhmedHeshamC/b2b-ai-roi-benchmarks-2026"
MCP_REPO_URL = "https://github.com/AhmedHeshamC/mcp-security-policy-pack"

SUITES: list[dict] = [
    {
        "domain": "kyascreening.com",
        "group": "fintech",
        "badge": "FINTECH & AGENTIC PAYMENTS · KYA COMPLIANCE",
        "title": "Know Your Agent (KYA) Payment Exposure & Policy Calculator",
        "desc": "Quantify unauthorized autonomous agent spend across card-network Agent Pay and irreversible HTTP x402 stablecoin rails, and export pre-settlement KYA policy JSON.",
        "accent": "#38bdf8",
        "soft": "rgba(56,189,248,0.14)",
        "border": "rgba(56,189,248,0.38)",
        "dataset_file": "benchmarks/kya_agentic_payments_2026.json",
        "url": "https://kyascreening.com/",
        "embed_url": "https://kyascreening.com/embed/",
        "highlights": [
            ("Unscreened vs. KYA Dispute Loss", "28–55 bps → 5–12 bps"),
            ("Escalated Flag Triage Cost", "$14–$26 → $1.80–$4.50"),
            ("Year-1 KYA Stack TCO (DIY vs API)", "$245k–$370k → $28k–$75k"),
        ],
        "guides": [
            ("2027 KYA Compliance Checklist", "https://kyascreening.com/know-your-agent-kya-compliance-checklist/"),
            ("HTTP x402 & Stablecoin KYA Screening", "https://kyascreening.com/x402-stablecoin-agent-payment-screening/"),
            ("Build vs. Buy KYA Screening TCO", "https://kyascreening.com/build-vs-buy-kya-screening-api-cost/"),
        ],
    },
    {
        "domain": "modelcontextguard.com",
        "group": "security",
        "badge": "OWASP MCP TOP 10 · INTERACTIVE SECURITY AUDITOR",
        "title": "Model Context Protocol (MCP) Server Security Posture Auditor",
        "desc": "Evaluate enterprise MCP gateways, OAuth 2.1 token audience controls, tool-poisoning defenses, and rootless sandbox boundaries against 2026 OWASP MCP guidance.",
        "accent": "#06b6d4",
        "soft": "rgba(6,182,212,0.14)",
        "border": "rgba(6,182,212,0.38)",
        "dataset_file": None,
        "external_pack_url": MCP_REPO_URL,
        "external_pack_label": "MCP Policy Pack (JSON Schema + CLI)",
        "url": "https://modelcontextguard.com/",
        "embed_url": "https://modelcontextguard.com/embed/",
        "highlights": [
            ("Evaluated Security Controls", "12 Weighted OWASP MCP Gates"),
            ("Token Passthrough Defense", "OAuth 2.1 aud + Scoped Broker"),
            ("Session Architecture", "Stateless Server-Minted Handles"),
        ],
        "guides": [
            ("OWASP MCP Top 10 Checklist", "https://modelcontextguard.com/owasp-mcp-top-10-checklist/"),
            ("Banning Raw Token Passthrough", "https://modelcontextguard.com/mcp-token-passthrough-security/"),
            ("Enterprise MCP Gateway vs. API Gateway", "https://modelcontextguard.com/mcp-gateway-vs-api-gateway/"),
        ],
    },
    {
        "domain": "toolcallsecurity.com",
        "group": "security",
        "badge": "OWASP ASI02 · TOOL-CALL POLICY GENERATOR",
        "title": "AI Agent Tool-Call Blast Radius & Guardrail Policy Builder",
        "desc": "Simulate LLM tool-call exploit exposure across shell, SQL, outbound email, HTTP egress, and OAuth tokens, and generate a least-privilege JSON runtime policy.",
        "accent": "#10b981",
        "soft": "rgba(16,185,129,0.14)",
        "border": "rgba(16,185,129,0.38)",
        "dataset_file": None,
        "external_pack_url": MCP_REPO_URL,
        "external_pack_label": "Companion Runtime Policy Templates",
        "url": "https://toolcallsecurity.com/",
        "embed_url": "https://toolcallsecurity.com/embed/",
        "highlights": [
            ("Primary Threat Vector", "OWASP ASI02 Tool Misuse"),
            ("Destructive Action Gate", "Human-in-the-Loop (HITL) Rules"),
            ("Policy Output Format", "Copy-Ready Runtime JSON Schema"),
        ],
        "guides": [
            ("OWASP ASI02 Tool Misuse Guide", "https://toolcallsecurity.com/owasp-asi02-tool-misuse/"),
            ("Agentic Firewall Egress Allowlists", "https://toolcallsecurity.com/agentic-firewall-egress-allowlist/"),
            ("Multi-Agent Privilege Escalation", "https://toolcallsecurity.com/multi-agent-delegation-privilege-escalation/"),
        ],
    },
    {
        "domain": "fnolagent.com",
        "group": "insurtech",
        "badge": "US P&C INSURTECH · FNOL CLAIMS ROI CALCULATOR",
        "title": "US Insurance First Notice of Loss (FNOL) Voice & Chat AI ROI",
        "desc": "Benchmark human call-center claims intake against deterministic Voice & Chat AI across handle time, cost per contained claim, and CAT storm surge elasticity.",
        "accent": "#f59e0b",
        "soft": "rgba(245,158,11,0.14)",
        "border": "rgba(245,158,11,0.38)",
        "dataset_file": "benchmarks/fnol_us_pc_2026.json",
        "url": "https://fnolagent.com/",
        "embed_url": "https://fnolagent.com/embed/",
        "highlights": [
            ("Average FNOL Handle Time", "12.3 min Human → 5.8 min AI"),
            ("Loaded Cost Per Contained Call", "$11–$24 → $1.40–$3.50"),
            ("Routine Claim Containment", "65%–82% Elastic 24/7 Intake"),
        ],
        "guides": [
            ("2026 US Voice AI FNOL Benchmarks", "https://fnolagent.com/fnol-voice-ai-benchmarks-2026/"),
            ("Auto Insurance Voice AI FNOL ROI", "https://fnolagent.com/auto-insurance-fnol-voice-ai-roi/"),
            ("MGA & TPA Cost-Per-Claim Math", "https://fnolagent.com/mga-tpa-fnol-cost-per-claim-benchmark/"),
        ],
    },
    {
        "domain": "soc2agent.net",
        "group": "compliance",
        "badge": "US STARTUP GRC · SOC 2 COST & READINESS ESTIMATOR",
        "title": "US Startup SOC 2 Type I & Type II Cost, Timeline & AI Savings",
        "desc": "Model CPA audit fees, internal engineering hours, Trust Services Criteria scope, and continuous AI evidence collection savings for Seed and Series A startups.",
        "accent": "#6366f1",
        "soft": "rgba(99,102,241,0.15)",
        "border": "rgba(99,102,241,0.40)",
        "dataset_file": "benchmarks/soc2_us_startup_2026.json",
        "url": "https://soc2agent.net/",
        "embed_url": "https://soc2agent.net/embed/",
        "highlights": [
            ("CPA Audit Fee Range (US)", "$18k–$45k → $12k–$32k Scoped"),
            ("Internal Engineering Prep Hours", "220–380 hrs → 45–95 hrs"),
            ("Time to Type I Readiness", "16–28 wks → 4–8 wks"),
        ],
        "guides": [
            ("SOC 2 Type II Cost Breakdown", "https://soc2agent.net/soc2-type-2-cost-breakdown-2026/"),
            ("Seed vs. Series A SOC 2 Budget", "https://soc2agent.net/soc2-cost-seed-vs-series-a-startup/"),
            ("SOC 2 AI Controls Checklist", "https://soc2agent.net/soc2-ai-controls-checklist/"),
        ],
    },
    {
        "domain": "redlineagent.net",
        "group": "compliance",
        "badge": "LEGALTECH CLM · CONTRACT REDLINE ROI & RISK SCANNER",
        "title": "Commercial Contract Redlining Spend & Clause Risk Calculator",
        "desc": "Quantify outside-counsel spend reduction, first-pass turnaround compression, and commercial clause exposure across US SaaS MSAs, DPAs, NDAs, and vendor agreements.",
        "accent": "#a855f7",
        "soft": "rgba(168,85,247,0.15)",
        "border": "rgba(168,85,247,0.40)",
        "dataset_file": "benchmarks/contract_redline_clm_2026.json",
        "url": "https://redlineagent.net/",
        "embed_url": "https://redlineagent.net/embed/",
        "highlights": [
            ("Unit Review Cost Per MSA / DPA", "$2,200–$4,800 → $180–$340"),
            ("First-Pass Turnaround Time", "24–96 hrs → 15–45 mins"),
            ("Outside-Counsel Spend Drop", "25%–38% Annual Reduction"),
        ],
        "guides": [
            ("AI Contract Redlining ROI Benchmarks", "https://redlineagent.net/ai-contract-redlining-roi-benchmarks/"),
            ("SaaS MSA Redline Playbook", "https://redlineagent.net/saas-msa-redline-playbook/"),
            ("In-House vs. Outside Counsel Cost", "https://redlineagent.net/in-house-legal-vs-outside-counsel-redline-cost/"),
        ],
    },
    {
        "domain": "rfqagent.net",
        "group": "supplychain",
        "badge": "SUPPLY CHAIN AI · RFQ AUTOMATION ROI CALCULATOR",
        "title": "Manufacturing & Procurement RFQ AI Automation Savings Model",
        "desc": "Calculate buyer labor hours freed on supplier follow-ups and PDF quote normalization alongside direct material unit-price compression from broader multi-bid coverage.",
        "accent": "#14b8a6",
        "soft": "rgba(20,184,166,0.14)",
        "border": "rgba(20,184,166,0.38)",
        "dataset_file": "benchmarks/procurement_rfq_ai_2026.json",
        "url": "https://rfqagent.net/",
        "embed_url": "https://rfqagent.net/embed/",
        "highlights": [
            ("Manual Buyer Hours Per RFQ", "2.5–5.5 hrs → 0.4–1.1 hrs"),
            ("Competitive Bids Collected", "1.1–1.8 → 3.0–4.5 Bids / RFQ"),
            ("Addressable Material Savings", "2.0%–5.0% Price Compression"),
        ],
        "guides": [
            ("Manufacturing RFQ Automation Guide", "https://rfqagent.net/manufacturing-rfq-automation-guide/"),
            ("Multi-Bid Supplier Savings Math", "https://rfqagent.net/multi-bid-supplier-savings-math/"),
            ("ERP RFQ Quote Normalization", "https://rfqagent.net/erp-rfq-quote-normalization/"),
        ],
    },
]

LEGAL_DISCLAIMER = (
    "Independent Open-Data Resource & Disclaimers: All benchmark ranges and calculators are illustrative US B2B "
    "planning estimates published strictly for educational and informational modeling as-is with no warranty — not "
    "legal, CPA/audit, BSA/AML regulatory compliance, MSB licensing, actuarial, insurance, formal security "
    "certification, or financial advice. Independent Trademark Notice: This project is not affiliated with, "
    "sponsored, or endorsed by AICPA, OWASP Foundation, Visa, Mastercard, FinCEN, OFAC, Guidewire, Duck Creek, "
    "Vanta, Drata, SAP, Oracle NetSuite, Epicor, or any third-party vendor; AICPA®, SOC for Service Organizations, "
    "OWASP®, and all third-party trademarks belong to their respective owners. Privacy Notice: This static portal "
    "and its linked client-side calculators run 100% locally in your browser with zero tracking cookies (linked "
    "calculator domains use cookie-free aggregate Cloudflare Web Analytics); optional contact forms on linked "
    "domains transmit only user-entered inquiry fields directly to the domain owner."
)


def fmt_val(val_str: str, unit: str) -> str:
    v = float(val_str)
    if unit == "USD":
        if v >= 1000:
            return f"${int(round(v)):,}"
        if abs(v - round(v)) < 1e-6:
            return f"${int(round(v))}"
        return f"${v:.2f}"
    if unit == "percent":
        return f"{v:g}%"
    if unit == "bps":
        return f"{v:g} bps"
    return f"{v:g} {unit}"


def render_favicons(out_dir: Path) -> None:
    from PIL import Image, ImageDraw, ImageFont

    size = 384
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rounded_rectangle([16, 16, size - 16, size - 16], radius=76, fill="#0b1220", outline="#38bdf8", width=16)
    draw.rounded_rectangle([54, 54, size - 54, size - 54], radius=44, fill=(17, 28, 51, 255), outline=(51, 65, 85, 180), width=6)
    draw.rounded_rectangle([84, 276, size - 84, 298], radius=10, fill="#10b981")

    font = None
    for cand in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ):
        if Path(cand).is_file():
            font = ImageFont.truetype(cand, 92)
            break
    if font is None:
        font = ImageFont.load_default()
    code = "B2B"
    bbox = draw.textbbox((0, 0), code, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(((size - tw) // 2 - bbox[0], (size - th) // 2 - bbox[1] - 10), code, fill="#f8fafc", font=font)

    out192 = img.resize((192, 192), Image.Resampling.LANCZOS)
    out192.save(out_dir / "icon-192.png", format="PNG", optimize=True)
    out192.save(out_dir / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])


def render_og_card_png(out_path: Path) -> None:
    from PIL import Image, ImageDraw, ImageFont

    img = Image.new("RGB", (1200, 630), "#07090f")
    draw = ImageDraw.Draw(img)
    # Multi-accent top bar reflecting the 7 B2B suite colors
    accents = ["#38bdf8", "#06b6d4", "#10b981", "#f59e0b", "#6366f1", "#a855f7", "#14b8a6"]
    seg_w = 1200 // len(accents)
    for idx, col in enumerate(accents):
        x0 = idx * seg_w
        x1 = 1200 if idx == len(accents) - 1 else (idx + 1) * seg_w
        draw.rectangle([x0, 0, x1, 12], fill=col)

    draw.rounded_rectangle([48, 48, 1152, 582], radius=24, fill="#0f1420", outline="#38bdf8", width=2)

    def load_font(sz: int, bold: bool = False):
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        ]
        for c in candidates:
            if Path(c).is_file():
                return ImageFont.truetype(c, sz)
        return ImageFont.load_default()

    f_badge = load_font(22, True)
    f_title = load_font(46, True)
    f_sub = load_font(26, False)
    f_foot = load_font(22, True)

    draw.text((88, 92), "OPEN-SOURCE US B2B BENCHMARKS · JSON + CSV + LIVE TOOLS", fill="#38bdf8", font=f_badge)
    draw.text((88, 148), "2026–2027 Enterprise AI ROI,", fill="#f8fafc", font=f_title)
    draw.text((88, 206), "Agent Security & KYA Benchmarks", fill="#f8fafc", font=f_title)
    draw.text((88, 286), "7 Client-Side Calculators · 5 Validated US Datasets · MIT License", fill="#9aa7bd", font=f_sub)
    draw.text((88, 332), "KYA Screening · MCP Security · Tool-Call Policy · FNOL · SOC 2 · CLM · RFQ", fill="#cbd5e1", font=f_sub)
    draw.text((88, 512), "Zero Dependencies  ·  100% Local Browser Execution  ·  Cookie-Free", fill="#10b981", font=f_foot)
    img.save(out_path, format="PNG", optimize=True)


def build_index_html() -> str:
    csv_text = (BENCH_DIR / "summary_2026.csv").read_text(encoding="utf-8")
    csv_rows = list(csv.DictReader(csv_text.splitlines()))

    cards_html: list[str] = []
    for s in SUITES:
        hl_rows = "".join(
            f'<div class="b-row"><span>{html.escape(k)}</span><strong>{html.escape(v)}</strong></div>'
            for k, v in s["highlights"]
        )
        guide_links = "".join(
            f'<li><a href="{html.escape(g_url)}">{html.escape(g_label)} →</a></li>'
            for g_label, g_url in s["guides"]
        )
        if s.get("dataset_file"):
            data_link_html = (
                f'<a class="pill-link" href="./{html.escape(s["dataset_file"])}">'
                f'JSON Dataset: <code>{html.escape(s["dataset_file"].split("/")[-1])}</code></a>'
            )
        else:
            data_link_html = (
                f'<a class="pill-link" href="{html.escape(s["external_pack_url"])}" target="_blank" rel="noopener noreferrer">'
                f'{html.escape(s["external_pack_label"])} ↗</a>'
            )

        search_blob = f"{s['domain']} {s['badge']} {s['title']} {s['desc']}".lower()
        cards_html.append(
            f"""
      <article class="suite-card" data-group="{html.escape(s['group'])}" data-search="{html.escape(search_blob)}" style="--card-accent:{s['accent']};--card-soft:{s['soft']};--card-border:{s['border']};">
        <div class="suite-top-accent"></div>
        <div class="suite-body">
          <div class="suite-meta">
            <span class="suite-badge">{html.escape(s['badge'])}</span>
            <a class="domain-chip" href="{html.escape(s['url'])}">{html.escape(s['domain'])}</a>
          </div>
          <h2><a href="{html.escape(s['url'])}">{html.escape(s['title'])}</a></h2>
          <p class="muted">{html.escape(s['desc'])}</p>
          <div class="breakdown">{hl_rows}</div>
          <div class="data-row">{data_link_html}</div>
          <div class="guides-mini">
            <span class="subhead">Reference Buyer Guides</span>
            <ul>{guide_links}</ul>
          </div>
          <div class="btn-row">
            <a class="btn-primary" href="{html.escape(s['url'])}">Launch Interactive Tool →</a>
            <a class="btn-ghost" href="{html.escape(s['embed_url'])}">Embed Widget</a>
          </div>
        </div>
      </article>"""
        )

    domain_accent_map = {s["url"]: s["accent"] for s in SUITES}
    table_rows_html: list[str] = []
    for r in csv_rows:
        unit = r["unit"]
        base_range = f"{fmt_val(r['baseline_low'], unit)} – {fmt_val(r['baseline_high'], unit)}"
        ai_range = f"{fmt_val(r['ai_low'], unit)} – {fmt_val(r['ai_high'], unit)}"
        calc_url = r["calculator_url"]
        dom_label = calc_url.replace("https://", "").strip("/")
        acc = domain_accent_map.get(calc_url, "#38bdf8")
        table_rows_html.append(
            f"<tr>"
            f"<td><code>{html.escape(r['dataset_id'])}</code></td>"
            f"<td><strong>{html.escape(r['label'])}</strong></td>"
            f"<td>{html.escape(base_range)}</td>"
            f"<td class=\"ai-col\">{html.escape(ai_range)}</td>"
            f'<td><a href="{html.escape(calc_url)}" style="color:{acc};font-weight:700;">{html.escape(dom_label)} →</a></td>'
            f"</tr>"
        )

    creator_org = {
        "@type": "Organization",
        "name": "US B2B AI & KYA Open Benchmarks",
        "url": REPO_URL,
    }
    datasets_ld = []
    for jf in sorted(BENCH_DIR.glob("*.json")):
        d = json.loads(jf.read_text(encoding="utf-8"))
        datasets_ld.append(
            {
                "@type": "Dataset",
                "name": d["title"],
                "description": f"Open-source US B2B benchmark dataset ({d['dataset_id']}) with interactive calculator at {d['interactive_calculator_url']}",
                "url": f"{PAGES_URL}benchmarks/{jf.name}",
                "creator": creator_org,
                "spatialCoverage": "US",
                "license": "https://opensource.org/licenses/MIT",
                "isAccessibleForFree": True,
                "distribution": [
                    {
                        "@type": "DataDownload",
                        "encodingFormat": "application/json",
                        "contentUrl": f"{PAGES_URL}benchmarks/{jf.name}",
                    }
                ],
            }
        )
    datasets_ld.extend(
        [
            {
                "@type": "Dataset",
                "name": "MCP Agent Tool-Call Security Controls & Baseline Policy Pack (2026)",
                "description": "Independent open-source MCP gateway security baseline templates & zero-dependency validator paired with ModelContextGuard.com.",
                "url": f"{MCP_REPO_URL}/blob/main/policies/mcp-asi02-coding-agent.json",
                "creator": creator_org,
                "spatialCoverage": "US",
                "license": "https://opensource.org/licenses/MIT",
                "isAccessibleForFree": True,
                "distribution": [
                    {
                        "@type": "DataDownload",
                        "encodingFormat": "application/json",
                        "contentUrl": "https://raw.githubusercontent.com/AhmedHeshamC/mcp-security-policy-pack/main/policies/mcp-asi02-coding-agent.json",
                    }
                ],
            },
            {
                "@type": "Dataset",
                "name": "AI Agent Tool-Call Runtime Guardrail JSON Schema & ASI02 Pack (2026)",
                "description": "Independent open-source JSON Schema and runtime policy templates for least-privilege AI agent tool-call guardrails paired with ToolCallSecurity.com.",
                "url": "https://toolcallsecurity.com/schemas/mcp-policy-2026.schema.json",
                "creator": creator_org,
                "spatialCoverage": "US",
                "license": "https://opensource.org/licenses/MIT",
                "isAccessibleForFree": True,
                "distribution": [
                    {
                        "@type": "DataDownload",
                        "encodingFormat": "application/schema+json",
                        "contentUrl": "https://toolcallsecurity.com/schemas/mcp-policy-2026.schema.json",
                    }
                ],
            },
        ]
    )

    ld_catalog = {
        "@context": "https://schema.org",
        "@type": "DataCatalog",
        "name": "2026–2027 US B2B AI ROI, Agent Security & KYA Compliance Benchmarks",
        "description": "Open-source US B2B operational cost, Know Your Agent (KYA) payment compliance, OWASP MCP security, and AI ROI JSON/CSV datasets paired with 7 free client-side calculators.",
        "url": PAGES_URL,
        "creator": creator_org,
        "image": f"{PAGES_URL}og-card.png",
        "license": "https://opensource.org/licenses/MIT",
        "dataset": datasets_ld,
    }

    title = "2026 US B2B AI ROI, MCP Security & KYA Benchmarks"
    desc = "Open-source 2026 US B2B JSON/CSV benchmarks for KYA payments, OWASP MCP security, FNOL, SOC 2, Legal CLM & RFQ paired with 7 free calculators."

    return f"""<!DOCTYPE html>
<html lang="en-US">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{PAGES_URL}">
  <link rel="icon" href="./favicon.ico" sizes="48x48" />
  <link rel="icon" type="image/png" sizes="192x192" href="./icon-192.png" />
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="US B2B AI &amp; KYA Open Benchmarks">
  <meta property="og:url" content="{PAGES_URL}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:image" content="{PAGES_URL}og-card.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(desc)}">
  <meta name="twitter:image" content="{PAGES_URL}og-card.png">
  <script type="application/ld+json">{json.dumps(ld_catalog).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")}</script>
  <style>
    :root {{
      --bg: #07090f;
      --surface: #0f1420;
      --surface-2: #151c2c;
      --border: rgba(255,255,255,0.10);
      --text: #f3f6fc;
      --muted: #9aa7bd;
      --accent: #38bdf8;
      --accent-soft: rgba(56,189,248,0.14);
      --accent-border: rgba(56,189,248,0.38);
      --radius: 14px;
    }}
    *, *::before, *::after {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; max-width: 100%; overflow-x: hidden; }}
    body {{
      margin: 0;
      max-width: 100%;
      overflow-x: hidden;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, Helvetica, Arial, sans-serif;
      background:
        radial-gradient(circle at 16% 0%, rgba(56,189,248,0.14), transparent 40%),
        radial-gradient(circle at 86% 6%, rgba(16,185,129,0.11), transparent 36%),
        var(--bg);
      color: var(--text);
      line-height: 1.58;
      -webkit-font-smoothing: antialiased;
    }}
    a {{ color: var(--accent); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    h1, h2, h3, p, li, a, code, pre, td, th {{ overflow-wrap: anywhere; word-break: break-word; }}
    code {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      background: rgba(255,255,255,0.07);
      padding: 2px 6px;
      border-radius: 6px;
      font-size: 0.9em;
    }}
    .top-bar {{
      position: sticky;
      top: 0;
      z-index: 40;
      background: rgba(7, 9, 15, 0.92);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--accent-border);
      padding: 10px 16px;
    }}
    @media (max-width: 768px) {{ .top-bar {{ position: static; }} }}
    .top-bar-inner {{
      max-width: 1160px;
      margin: 0 auto;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      font-size: 13.5px;
    }}
    .brand-pill {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-weight: 600;
    }}
    .dot {{
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: #10b981;
      box-shadow: 0 0 12px #10b981;
      flex-shrink: 0;
    }}
    .top-actions {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
    .bar-btn {{
      background: var(--surface-2);
      color: var(--text);
      border: 1px solid var(--border);
      font-weight: 600;
      padding: 6px 12px;
      border-radius: 999px;
      font-size: 12.5px;
    }}
    .bar-btn-primary {{
      background: var(--accent);
      color: #04070c;
      border-color: transparent;
      font-weight: 700;
    }}
    .bar-btn:hover {{ text-decoration: none; filter: brightness(1.08); }}
    .wrap {{
      max-width: 1160px;
      margin: 0 auto;
      padding: 38px 20px 72px;
    }}
    @media (max-width: 420px) {{
      .wrap {{ padding: 24px 12px 52px; }}
    }}
    .hero-badge {{
      display: inline-block;
      font-size: 11.5px;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--accent);
      background: var(--accent-soft);
      border: 1px solid var(--accent-border);
      padding: 5px 12px;
      border-radius: 999px;
      margin-bottom: 14px;
    }}
    h1 {{
      font-size: clamp(27px, 4.2vw, 44px);
      line-height: 1.13;
      letter-spacing: -0.025em;
      margin: 0 0 14px;
      max-width: 900px;
    }}
    .hero-sub {{
      color: var(--muted);
      font-size: 17px;
      max-width: 820px;
      margin: 0 0 24px;
    }}
    .kpi-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(min(100%, 220px), 1fr));
      gap: 12px;
      margin-bottom: 28px;
    }}
    .kpi-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 15px 16px;
      min-width: 0;
    }}
    .kpi-card span {{
      display: block;
      font-size: 11.5px;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--muted);
      margin-bottom: 4px;
    }}
    .kpi-card strong {{
      font-size: 22px;
      color: var(--text);
    }}
    .filter-bar {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 14px 16px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 22px;
    }}
    .pill-row {{ display: flex; flex-wrap: wrap; gap: 7px; }}
    .filter-pill {{
      background: var(--surface-2);
      color: var(--muted);
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 6px 13px;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      font-family: inherit;
    }}
    .filter-pill:hover, .filter-pill.active {{
      color: #04070c;
      background: var(--accent);
      border-color: var(--accent);
    }}
    .search-input {{
      background: var(--surface-2);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 9px;
      padding: 8px 12px;
      font-size: 13.5px;
      min-width: min(100%, 250px);
      flex: 1;
      max-width: 320px;
      font-family: inherit;
    }}
    .search-input:focus {{ outline: none; border-color: var(--accent); }}
    .suites-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(min(100%, 330px), 1fr));
      gap: 18px;
      margin-bottom: 42px;
    }}
    .suite-card {{
      background: var(--surface);
      border: 1px solid var(--card-border, var(--border));
      border-radius: 16px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      min-width: 0;
      box-shadow: 0 10px 28px rgba(0, 0, 0, 0.28);
    }}
    .suite-card[hidden] {{ display: none !important; }}
    .suite-top-accent {{
      height: 5px;
      width: 100%;
      background: var(--card-accent);
    }}
    .suite-body {{
      padding: 20px;
      display: flex;
      flex-direction: column;
      flex: 1;
      min-width: 0;
    }}
    @media (max-width: 420px) {{
      .suite-body {{ padding: 16px 12px; }}
    }}
    .suite-meta {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 10px;
    }}
    .suite-badge {{
      font-size: 10.5px;
      font-weight: 700;
      letter-spacing: 0.07em;
      color: var(--card-accent);
      background: var(--card-soft);
      border: 1px solid var(--card-border);
      padding: 3px 9px;
      border-radius: 999px;
    }}
    .domain-chip {{
      font-size: 12px;
      font-weight: 700;
      color: var(--text);
      background: var(--surface-2);
      border: 1px solid var(--border);
      padding: 3px 9px;
      border-radius: 8px;
    }}
    .suite-card h2 {{
      font-size: 18.5px;
      line-height: 1.28;
      margin: 0 0 8px;
    }}
    .suite-card h2 a {{ color: var(--text); }}
    .suite-card h2 a:hover {{ color: var(--card-accent); text-decoration: none; }}
    .muted {{ color: var(--muted); font-size: 14px; margin: 0 0 14px; }}
    .breakdown {{
      display: flex;
      flex-direction: column;
      gap: 7px;
      margin-bottom: 12px;
    }}
    .b-row {{
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 8px;
      padding: 8px 11px;
      background: var(--surface-2);
      border-radius: 9px;
      font-size: 13px;
      color: var(--muted);
    }}
    .b-row strong {{ color: var(--text); }}
    .data-row {{ margin-bottom: 12px; }}
    .pill-link {{
      display: inline-block;
      font-size: 12.5px;
      color: var(--card-accent);
      background: var(--card-soft);
      border: 1px solid var(--card-border);
      padding: 5px 10px;
      border-radius: 8px;
      font-weight: 600;
    }}
    .guides-mini {{
      margin-bottom: 16px;
      padding-top: 10px;
      border-top: 1px solid var(--border);
      flex: 1;
    }}
    .subhead {{
      display: block;
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--muted);
      margin-bottom: 6px;
      font-weight: 700;
    }}
    .guides-mini ul {{
      list-style: none;
      padding: 0;
      margin: 0;
      display: flex;
      flex-direction: column;
      gap: 5px;
      font-size: 13px;
    }}
    .guides-mini a {{ color: var(--muted); }}
    .guides-mini a:hover {{ color: var(--card-accent); }}
    .btn-row {{ display: flex; flex-wrap: wrap; gap: 9px; align-items: center; margin-top: auto; }}
    .btn-primary {{
      background: var(--card-accent, var(--accent));
      color: #04070c;
      border: none;
      border-radius: 10px;
      padding: 10px 15px;
      font-weight: 700;
      font-size: 13.5px;
      cursor: pointer;
      display: inline-block;
    }}
    .btn-primary:hover {{ text-decoration: none; filter: brightness(1.08); }}
    .btn-ghost {{
      background: transparent;
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 9px 13px;
      font-weight: 600;
      font-size: 13.5px;
      cursor: pointer;
      display: inline-block;
    }}
    .btn-ghost:hover {{ border-color: var(--card-accent, var(--accent)); text-decoration: none; }}
    .section-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 24px;
      margin-bottom: 28px;
    }}
    @media (max-width: 420px) {{
      .section-card {{ padding: 16px 12px; }}
    }}
    .section-head {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin-bottom: 14px;
    }}
    .section-head h2 {{ margin: 0; font-size: 21px; }}
    .table-wrap {{
      width: 100%;
      max-width: 100%;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
      border: 1px solid var(--border);
      border-radius: 12px;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      background: var(--surface);
      font-size: 13.5px;
    }}
    th, td {{
      text-align: left;
      padding: 11px 13px;
      border-bottom: 1px solid var(--border);
    }}
    th {{
      background: var(--surface-2);
      color: var(--accent);
      font-size: 11.5px;
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }}
    .ai-col {{ color: #6ee7b7; font-weight: 600; }}
    pre.code-box {{
      background: #05080f;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px;
      font-size: 12.5px;
      overflow-x: auto;
      white-space: pre-wrap;
      max-width: 100%;
      color: #cfe8ff;
      margin: 10px 0 0;
    }}
    .copy-msg {{ font-size: 12.5px; color: #10b981; min-height: 18px; margin: 8px 0 0; }}
    .empty-state {{
      background: var(--surface);
      border: 1px dashed var(--border);
      border-radius: 14px;
      padding: 28px;
      text-align: center;
      color: var(--muted);
      margin-bottom: 28px;
    }}
    footer {{
      margin-top: 44px;
      padding-top: 20px;
      border-top: 1px solid var(--border);
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 10px;
      font-size: 13px;
      color: var(--muted);
    }}
    .legal-note {{
      width: 100%;
      margin-top: 10px;
      padding-top: 12px;
      border-top: 1px solid var(--border);
      font-size: 12px;
      line-height: 1.58;
      color: var(--muted);
    }}
  </style>
</head>
<body>
  <header class="top-bar">
    <div class="top-bar-inner">
      <div class="brand-pill">
        <span class="dot"></span>
        <span><strong>US B2B AI &amp; KYA Open Benchmarks</strong> · MIT-Licensed JSON/CSV + 7 Live Calculators</span>
      </div>
      <div class="top-actions">
        <a class="bar-btn" href="./benchmarks/summary_2026.csv">Download Master CSV</a>
        <a class="bar-btn bar-btn-primary" href="{REPO_URL}" target="_blank" rel="noopener noreferrer">GitHub Repository ↗</a>
      </div>
    </div>
  </header>

  <main class="wrap">
    <section>
      <div class="hero-badge">2026–2027 US ENTERPRISE EDITION · ZERO-DEPENDENCY OPEN DATA</div>
      <h1>Open-Source US B2B AI ROI, Agent Security &amp; Know Your Agent (KYA) Benchmarks</h1>
      <p class="hero-sub">Structured, machine-validated US operational cost, payment compliance, and agentic security datasets paired with seven 100% client-side interactive calculators and cookie-free embeddable widgets for FinTech, AppSec, InsurTech, Legal, and Procurement teams.</p>

      <div class="kpi-grid">
        <div class="kpi-card"><span>Interactive Calculators</span><strong>7 Live Suites</strong></div>
        <div class="kpi-card"><span>Open JSON &amp; Policy Packs</span><strong>5 Datasets + MCP Pack</strong></div>
        <div class="kpi-card"><span>Reconciled US Metrics</span><strong>{len(csv_rows)} Benchmarks</strong></div>
        <div class="kpi-card"><span>Runtime Architecture</span><strong>100% Client-Side</strong></div>
      </div>
    </section>

    <section aria-label="Filter interactive benchmark suites">
      <div class="filter-bar">
        <div class="pill-row" role="tablist" aria-label="Benchmark verticals">
          <button type="button" class="filter-pill active" role="tab" aria-selected="true" data-filter="all">All 7 Suites</button>
          <button type="button" class="filter-pill" role="tab" aria-selected="false" data-filter="fintech">FinTech &amp; KYA</button>
          <button type="button" class="filter-pill" role="tab" aria-selected="false" data-filter="security">AI Agent Security</button>
          <button type="button" class="filter-pill" role="tab" aria-selected="false" data-filter="insurtech">US InsurTech</button>
          <button type="button" class="filter-pill" role="tab" aria-selected="false" data-filter="compliance">SOC 2 &amp; Legal CLM</button>
          <button type="button" class="filter-pill" role="tab" aria-selected="false" data-filter="supplychain">Procurement RFQ</button>
        </div>
        <input type="search" id="hub-filter" class="search-input" placeholder="Filter by keyword (KYA, x402, MCP, FNOL, SOC 2...)" aria-label="Filter suites by keyword" maxlength="80">
      </div>

      <div id="suites-grid" class="suites-grid">{''.join(cards_html)}
      </div>
      <div id="empty-msg" class="empty-state" hidden>No benchmark suites matched your filter. Try clearing the search box.</div>
    </section>

    <section class="section-card">
      <div class="section-head">
        <div>
          <h2>Consolidated US Benchmark Rollup (<code>benchmarks/summary_2026.csv</code>)</h2>
          <p class="muted" style="margin:4px 0 0;">1:1 schema-reconciled baseline vs. AI-assisted / KYA-enforced operating ranges across US enterprise workflows (USD).</p>
        </div>
        <div class="btn-row">
          <button type="button" id="copy-csv-btn" class="btn-ghost">Copy Raw CSV</button>
          <a class="btn-ghost" href="./benchmarks/summary_2026.csv">Open CSV File →</a>
        </div>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Dataset ID</th>
              <th>US Enterprise Metric</th>
              <th>Unassisted / Unscreened Baseline</th>
              <th>AI / KYA-Verified Range</th>
              <th>Interactive Model</th>
            </tr>
          </thead>
          <tbody>
            {''.join(table_rows_html)}
          </tbody>
        </table>
      </div>
      <p id="csv-copy-msg" class="copy-msg" aria-live="polite"></p>
    </section>

    <section class="section-card">
      <div class="section-head">
        <h2>Zero-Dependency Local Validation &amp; JSON Schema</h2>
      </div>
      <p class="muted" style="margin-bottom:8px;">Every JSON dataset under <code>benchmarks/</code> is strictly validated for finite non-negative bounds, range ordering (<code>low &lt;= high</code>), USD currency normalization, and 1:1 reconciliation with <code>summary_2026.csv</code> using Python 3.10+ standard library only:</p>
      <pre class="code-box">git clone {REPO_URL}.git
cd b2b-ai-roi-benchmarks-2026
python3 scripts/validate_benchmarks.py
python3 tests/test_extreme_prejudice.py</pre>
    </section>

    <footer>
      <span><strong>US B2B AI ROI, Security &amp; KYA Benchmarks</strong> · MIT License</span>
      <span>Source &amp; Datasets: <a href="{REPO_URL}" target="_blank" rel="noopener noreferrer">github.com/AhmedHeshamC/b2b-ai-roi-benchmarks-2026</a> · Companion Security Pack: <a href="{MCP_REPO_URL}" target="_blank" rel="noopener noreferrer">mcp-security-policy-pack</a></span>
      <div class="legal-note">{html.escape(LEGAL_DISCLAIMER)}</div>
    </footer>
  </main>

  <script src="./app.js" defer></script>
</body>
</html>
"""


def build_app_js() -> str:
    csv_text = (BENCH_DIR / "summary_2026.csv").read_text(encoding="utf-8")
    return f"""(function(){{
  const RAW_CSV = {json.dumps(csv_text)};
  const pills = Array.from(document.querySelectorAll(".filter-pill"));
  const cards = Array.from(document.querySelectorAll(".suite-card"));
  const searchEl = document.getElementById("hub-filter");
  const emptyEl = document.getElementById("empty-msg");
  let activeGroup = "all";

  function copyTextSafe(text, msgEl, okMsg, failMsg) {{
    function fallbackCopy() {{
      try {{
        const ta = document.createElement("textarea");
        ta.value = String(text || "");
        ta.setAttribute("readonly", "");
        ta.style.position = "fixed";
        ta.style.top = "-9999px";
        ta.style.left = "-9999px";
        document.body.appendChild(ta);
        ta.focus();
        ta.select();
        const ok = Boolean(document.execCommand && document.execCommand("copy"));
        document.body.removeChild(ta);
        if (msgEl) msgEl.textContent = ok ? okMsg : failMsg;
      }} catch (_err) {{
        if (msgEl) msgEl.textContent = failMsg;
      }}
    }}
    if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {{
      navigator.clipboard.writeText(String(text || "")).then(function(){{
        if (msgEl) msgEl.textContent = okMsg;
      }}).catch(fallbackCopy);
    }} else {{
      fallbackCopy();
    }}
  }}

  function applyFilter(){{
    const q = String((searchEl && searchEl.value) || "").trim().toLowerCase().slice(0, 80);
    let shown = 0;
    cards.forEach(function(card){{
      const grp = card.getAttribute("data-group") || "";
      const hay = card.getAttribute("data-search") || "";
      const groupOk = (activeGroup === "all") || (grp === activeGroup);
      const queryOk = !q || hay.indexOf(q) !== -1;
      const vis = groupOk && queryOk;
      card.hidden = !vis;
      if (vis) shown++;
    }});
    if (emptyEl) emptyEl.hidden = shown > 0;
  }}

  pills.forEach(function(btn){{
    btn.addEventListener("click", function(){{
      pills.forEach(function(p){{
        p.classList.remove("active");
        p.setAttribute("aria-selected", "false");
      }});
      btn.classList.add("active");
      btn.setAttribute("aria-selected", "true");
      activeGroup = btn.getAttribute("data-filter") || "all";
      applyFilter();
    }});
  }});

  if (searchEl) searchEl.addEventListener("input", applyFilter);

  const copyBtn = document.getElementById("copy-csv-btn");
  const copyMsg = document.getElementById("csv-copy-msg");
  if (copyBtn && copyMsg) {{
    copyBtn.addEventListener("click", function(){{
      copyTextSafe(
        RAW_CSV,
        copyMsg,
        "Master summary_2026.csv copied to clipboard.",
        "Clipboard copy blocked by browser permissions — click 'Open CSV File' instead."
      );
    }});
  }}
}})();
"""


def build_404_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en-US">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="noindex, nofollow">
  <title>404 Page Not Found — US B2B AI &amp; KYA Open Benchmarks</title>
  <link rel="icon" href="./favicon.ico" sizes="48x48" />
  <link rel="icon" type="image/png" sizes="192x192" href="./icon-192.png" />
  <style>
    body {{ margin:0; font-family:system-ui,-apple-system,sans-serif; background:#07090f; color:#f3f6fc; display:flex; align-items:center; justify-content:center; min-height:100vh; padding:24px; text-align:center; }}
    .card {{ max-width:520px; background:#0f1420; border:1px solid rgba(56,189,248,0.38); border-radius:16px; padding:32px 26px; }}
    h1 {{ margin:0 0 10px; font-size:26px; }}
    p {{ margin:0 0 20px; color:#9aa7bd; line-height:1.6; font-size:15px; }}
    a {{ display:inline-block; background:#38bdf8; color:#04070c; font-weight:700; text-decoration:none; padding:10px 18px; border-radius:10px; font-size:14px; }}
  </style>
</head>
<body>
  <main class="card">
    <h1>404 — Benchmark Resource Not Found</h1>
    <p>The requested path does not exist in the US B2B AI &amp; KYA Open Benchmarks portal.</p>
    <a href="{PAGES_URL}">Open Benchmark Portal &amp; Interactive Suites &rarr;</a>
  </main>
</body>
</html>
"""


def build_llms_txt() -> str:
    suite_lines = "\n".join(f"- {s['url']} — {s['title']}" for s in SUITES)
    ds_lines = "\n".join(
        f"- {PAGES_URL}benchmarks/{jf.name}" for jf in sorted(BENCH_DIR.glob("*.json"))
    )
    return f"""# 2026 US B2B AI ROI, MCP Security & KYA Benchmarks
> Open-source MIT-licensed US B2B operational cost, Know Your Agent (KYA) payment screening, OWASP MCP security, and AI ROI JSON/CSV datasets paired with 7 free client-side calculators.

## Portal & Source
- Live Data Portal: {PAGES_URL}
- GitHub Repository: {REPO_URL}
- Master CSV Rollup: {PAGES_URL}benchmarks/summary_2026.csv
- Companion MCP Security Policy Pack: {MCP_REPO_URL}

## JSON Benchmark Datasets
{ds_lines}

## Interactive US B2B Calculators (7 Suites)
{suite_lines}

## Disclaimer
{LEGAL_DISCLAIMER}
"""


def build_sitemap_xml() -> str:
    lastmod = "2026-12-29"
    urls = [
        (PAGES_URL, "weekly", "1.0"),
        (f"{PAGES_URL}benchmarks/summary_2026.csv", "monthly", "0.8"),
    ]
    for jf in sorted(BENCH_DIR.glob("*.json")):
        urls.append((f"{PAGES_URL}benchmarks/{jf.name}", "monthly", "0.8"))
    entries = "\n".join(
        f"""  <url>
    <loc>{loc}</loc>
    <lastmod>{lastmod}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{prio}</priority>
  </url>"""
        for loc, freq, prio in urls
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + entries
        + "\n</urlset>\n"
    )


def build_robots_txt() -> str:
    return (
        "User-agent: *\n"
        "Allow: /\n\n"
        "User-agent: Googlebot\n"
        "Allow: /\n\n"
        "User-agent: Bingbot\n"
        "Allow: /\n\n"
        "User-agent: GPTBot\n"
        "Allow: /\n\n"
        "User-agent: OAI-SearchBot\n"
        "Allow: /\n\n"
        "User-agent: ChatGPT-User\n"
        "Allow: /\n\n"
        "User-agent: ClaudeBot\n"
        "Allow: /\n\n"
        "User-agent: PerplexityBot\n"
        "Allow: /\n\n"
        f"Sitemap: {PAGES_URL}sitemap.xml\n"
    )


def main() -> int:
    (REPO_ROOT / ".nojekyll").write_text("", encoding="utf-8")
    render_favicons(REPO_ROOT)
    render_og_card_png(REPO_ROOT / "og-card.png")
    (REPO_ROOT / "index.html").write_text(build_index_html(), encoding="utf-8")
    (REPO_ROOT / "app.js").write_text(build_app_js(), encoding="utf-8")
    (REPO_ROOT / "404.html").write_text(build_404_html(), encoding="utf-8")
    (REPO_ROOT / "llms.txt").write_text(build_llms_txt(), encoding="utf-8")
    (REPO_ROOT / "sitemap.xml").write_text(build_sitemap_xml(), encoding="utf-8")
    (REPO_ROOT / "robots.txt").write_text(build_robots_txt(), encoding="utf-8")
    print("PAGES_PORTAL_BUILT_OK: index.html, app.js, 404.html, favicon.ico, icon-192.png, og-card.png, llms.txt, sitemap.xml, robots.txt, .nojekyll")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

