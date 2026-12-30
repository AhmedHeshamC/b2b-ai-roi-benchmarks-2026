#!/usr/bin/env python3
"""
Extreme-Prejudice Adversarial QA Suite for b2b-ai-roi-benchmarks-2026.
Tests:
  1. Production datasets pass schema, finite-bound & CSV 1:1 reconciliation with 0 errors.
  2. Adversarial malformed inputs (corrupt JSON, NaN/Infinity, negative numbers, inverted low>high,
     1e308 overflow, missing required keys, non-USD currency, CSV drift) are strictly REJECTED.
  3. Zero UK spellings, zero non-USD currencies, zero leaked personal emails/secrets/brand leaks.
  4. Optional --check-live-links verifies HTTP 200 on every external calculator, embed & guide URL.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import validate_benchmarks as vb  # noqa: E402

UK_PAT = re.compile(r"\b(?:colour|realise|favour|behaviour|organise|apologising|cancelling|centre|grey|whilst)\b", re.I)
BAD_CUR = re.compile(r"[£€]|\bEGP\b")
GENERIC_LEAK_PAT = re.compile(r"escrow\.com|afternic|sedo\.com|\bsedo\b|ghp_|github_pat_", re.I)
# Precomputed SHA-256 digests of isolated third-party/private identifiers (zero plaintext leakage in public repo)
FORBIDDEN_SHA256 = frozenset({
    "b4bcc602e1366451e6971558eaddc439753569d0e18383a103f71b242e94c134",
    "924dc19b1f358c136676071f2d8e56d5386eb933ef066d3533e19ab5b2a1eb7b",
    "79dbd1559665cc3a75940f4831ecee6b89651ce5c43fac45981abbd3c94031ce",
    "5fc18247284246febd9cbdf08222448096f85d5aa44fdb3a1a728d7c42803c55",
    "279a36995c4b5a6ad0b89261e305678aa83c820e5a87ee3a9a9df4d85b8af7db",
    "458f14bb176332ed6d22fe294bf31417f867804f01f16a592c57486e143bfe18",
    "778548706bc2701b06a1480c09a8feb77b2257e64a974b0556b94f6d2f22200d",
    "3864714b6da4aef5ee075d3fc680d8eb95e743cd7d56fa251990e18314374c65",
    "fb4b671266c82b2fd37e7f8b5ba87c5a2b6540fd61274bbe517217cb620b3a87",
    "2c2300ca26c9f15c33a3f18498d64f1139a0f63eb0f35145628add3fb092489f",
})


def find_forbidden_hash_leak(txt: str) -> str | None:
    low = txt.lower()
    words = re.findall(r"[a-z0-9]+", low)
    for w in words:
        h = hashlib.sha256(w.encode("utf-8")).hexdigest()
        if h in FORBIDDEN_SHA256:
            return f"sha256:{h[:12]}"
    for tok in re.findall(r"[a-z0-9]+(?:[._][a-z0-9]+)+", low):
        h = hashlib.sha256(tok.encode("utf-8")).hexdigest()
        if h in FORBIDDEN_SHA256:
            return f"sha256:{h[:12]}"
        parts = re.split(r"[._]", tok)
        if len(parts) >= 2:
            for sep in (".", "_"):
                h2 = hashlib.sha256(f"{parts[0]}{sep}{parts[1]}".encode("utf-8")).hexdigest()
                if h2 in FORBIDDEN_SHA256:
                    return f"sha256:{h2[:12]}"
    for i in range(len(words) - 1):
        h = hashlib.sha256(f"{words[i]} {words[i + 1]}".encode("utf-8")).hexdigest()
        if h in FORBIDDEN_SHA256:
            return f"sha256:{h[:12]}"
    return None


def run_qa(check_live_links: bool = False) -> int:
    fails: list[str] = []

    # 1. Production dataset integrity
    prod_errs = vb.validate_directory(REPO_ROOT / "benchmarks")
    fails.extend(prod_errs)

    # 2. Hygiene & brand-isolation scan across all tracked text files (skip .git, __pycache__, binaries)
    for p in REPO_ROOT.rglob("*"):
        if (
            not p.is_file()
            or ".git" in p.parts
            or "__pycache__" in p.parts
            or p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".ico", ".pyc", ".pyo"}
        ):
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        rel = str(p.relative_to(REPO_ROOT))
        hash_hit = find_forbidden_hash_leak(txt)
        if hash_hit:
            fails.append(f"ISOLATED_TOKEN_LEAK ({hash_hit}): {rel}")
        if p.name == "test_extreme_prejudice.py":
            continue
        if UK_PAT.search(txt):
            fails.append(f"UK_SPELLING ({UK_PAT.search(txt).group(0)}): {rel}")
        if BAD_CUR.search(txt):
            fails.append(f"NON_USD_CURRENCY: {rel}")
        if GENERIC_LEAK_PAT.search(txt):
            fails.append(f"LEAK ({GENERIC_LEAK_PAT.search(txt).group(0)}): {rel}")
        if "zero tracking cookies or telemetry" in txt.lower() or "zero-tracker" in txt.lower():
            fails.append(f"STALE_TELEMETRY_CLAIM: {rel}")

    # 2b. GitHub Pages dark-slate portal integrity & 7-domain visual parity checks
    for req_file in (".nojekyll", "index.html", "app.js", "404.html", "og-card.png", "favicon.ico", "icon-192.png", "llms.txt", "sitemap.xml", "robots.txt"):
        if not (REPO_ROOT / req_file).is_file():
            fails.append(f"MISSING_PAGES_ARTIFACT: {req_file}")
    robots_path = REPO_ROOT / "robots.txt"
    if robots_path.is_file():
        rob_txt = robots_path.read_text(encoding="utf-8")
        if "Allow: /" not in rob_txt or "Sitemap: https://ahmedheshamc.github.io/b2b-ai-roi-benchmarks-2026/sitemap.xml" not in rob_txt:
            fails.append("ROBOTS_TXT_MISSING_DIRECTIVES")
    og_path = REPO_ROOT / "og-card.png"
    if og_path.is_file() and not og_path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
        fails.append("CORRUPT_OG_PNG_HEADER: og-card.png")
    idx_path = REPO_ROOT / "index.html"
    if idx_path.is_file():
        idx_raw = idx_path.read_text(encoding="utf-8")
        if "innerHTML" in idx_raw or "document.write" in idx_raw or "eval(" in idx_raw:
            fails.append("XSS_SINK_IN_INDEX_HTML")
        if not re.search(r"@media\s*\(\s*max-width\s*:\s*768px\s*\)\s*\{\s*\.top-bar\s*\{\s*position\s*:\s*static", idx_raw):
            fails.append("MOBILE_TOP_BAR_NOT_STATIC")
        # Ensure zero executable inline <script> blocks (only ld+json or external src=)
        for sm in re.finditer(r"<script\b([^>]*)>(.*?)</script>", idx_raw, re.S | re.I):
            attrs, body = sm.group(1).lower(), sm.group(2).strip()
            if "ld+json" not in attrs and "src=" not in attrs and body:
                fails.append("EXECUTABLE_INLINE_SCRIPT_IN_INDEX_HTML")
        m_title = re.search(r"<title>(.*?)</title>", idx_raw, re.S | re.I)
        if not m_title or len(m_title.group(1).strip()) >= 65:
            fails.append(f"TITLE_TOO_LONG: {len(m_title.group(1).strip()) if m_title else 0}")
        m_desc = re.search(r'<meta name="description" content="([^"]+)"', idx_raw, re.I)
        if not m_desc or len(m_desc.group(1).strip()) >= 158:
            fails.append(f"META_DESC_TOO_LONG: {len(m_desc.group(1).strip()) if m_desc else 0}")
        for must_tok in (
            'rel="canonical" href="https://ahmedheshamc.github.io/b2b-ai-roi-benchmarks-2026/"',
            'rel="icon" href="./favicon.ico"',
            '<script src="./app.js" defer></script>',
            'role="tab"',
            'aria-selected="true"',
            'property="og:image"',
            'name="twitter:card"',
            "--bg: #07090f",
            "--surface: #0f1420",
            "#38bdf8",
            "#06b6d4",
            "#10b981",
            "#f59e0b",
            "#6366f1",
            "#a855f7",
            "#14b8a6",
            "https://kyascreening.com/",
            "https://modelcontextguard.com/",
            "https://toolcallsecurity.com/",
            "https://fnolagent.com/",
            "https://soc2agent.net/",
            "https://redlineagent.net/",
            "https://rfqagent.net/",
            "Privacy Notice:",
            "Cloudflare Web Analytics",
            "respective owners",
        ):
            if must_tok not in idx_raw:
                fails.append(f"INDEX_MISSING_TOKEN: {must_tok}")
        m_ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', idx_raw, re.S)
        if not m_ld:
            fails.append("INDEX_MISSING_JSONLD")
        else:
            ld_raw = m_ld.group(1)
            if any(ch in ld_raw for ch in ("<", ">", "&")):
                fails.append("INDEX_JSONLD_UNESCAPED_HTML_CHARS")
            try:
                ld_obj = json.loads(ld_raw)
                if ld_obj.get("@type") != "DataCatalog":
                    fails.append(f"INDEX_BAD_JSONLD_TYPE: {ld_obj.get('@type')}")
                if not ld_obj.get("creator"):
                    fails.append("INDEX_JSONLD_MISSING_CREATOR")
                ds_list = ld_obj.get("dataset") or []
                if len(ds_list) != 7:
                    fails.append(f"INDEX_JSONLD_DATASET_COUNT_NE_7: {len(ds_list)}")
                for ds in ds_list:
                    if not ds.get("creator"):
                        fails.append(f"INDEX_DATASET_MISSING_CREATOR: {ds.get('name')}")
                    if str(ds.get("name") or "").upper().startswith("OWASP "):
                        fails.append(f"INDEX_DATASET_STARTS_WITH_OWASP: {ds.get('name')}")
            except Exception as exc:
                fails.append(f"INDEX_INVALID_JSONLD: {exc}")
    app_js_path = REPO_ROOT / "app.js"
    if app_js_path.is_file():
        app_js = app_js_path.read_text(encoding="utf-8")
        if "innerHTML" in app_js or "document.write" in app_js or "eval(" in app_js:
            fails.append("XSS_SINK_IN_APP_JS")
    f404_path = REPO_ROOT / "404.html"
    if f404_path.is_file() and "noindex" not in f404_path.read_text(encoding="utf-8").lower():
        fails.append("404_HTML_MISSING_NOINDEX")

    # 3. Adversarial malformed dataset rejection tests
    sample = json.loads((REPO_ROOT / "benchmarks" / "fnol_us_pc_2026.json").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as td:
        tdir = Path(td)

        # 3a. Corrupt JSON syntax
        p1 = tdir / "corrupt.json"
        p1.write_text("{broken", encoding="utf-8")
        e1, _ = vb.validate_dataset(p1)
        if not e1:
            fails.append("ADVERSARIAL: corrupt JSON was not rejected")

        # 3b. NaN / Infinity constants & duplicate JSON keys
        p2 = tdir / "nan.json"
        p2.write_text(json.dumps(sample).replace("10.5", "NaN"), encoding="utf-8")
        e2, _ = vb.validate_dataset(p2)
        if not e2:
            fails.append("ADVERSARIAL: NaN constant was not rejected")

        p_dup_key = tdir / "dup_key.json"
        p_dup_key.write_text(json.dumps(sample).replace('"year": 2026', '"year": 2020, "year": 2026', 1), encoding="utf-8")
        e_dup, _ = vb.validate_dataset(p_dup_key)
        if not e_dup:
            fails.append("ADVERSARIAL: duplicate JSON key was not rejected")

        # 3b2. Recursive prototype-pollution keys (__proto__, constructor, prototype) at top-level and nested
        for proto_label, raw_mut in (
            ("proto_top", lambda s: s.replace('"year": 2026', '"__proto__": {"polluted": true}, "year": 2026', 1)),
            ("constructor_nested_metric", lambda s: s.replace('"unit": "minutes"', '"constructor": {"x": 1}, "unit": "minutes"', 1)),
            ("prototype_nested_segment", lambda s: s.replace('"ai_containment_pct": 88', '"prototype": {"x": 1}, "ai_containment_pct": 88', 1)),
        ):
            pp = tdir / f"{proto_label}.json"
            pp.write_text(raw_mut(json.dumps(sample)), encoding="utf-8")
            ep, _ = vb.validate_dataset(pp)
            if not ep:
                fails.append(f"ADVERSARIAL: prototype-pollution key case {proto_label} was not rejected")

        # 3c. Negative / overflow / inverted / non-USD / XSS / IMDS-SSRF / percent > 100 / segment currency / formula / bad unit
        for label, mut in (
            ("negative", lambda d: d["metrics"][0].update({"ai_low": -5.0})),
            ("overflow", lambda d: d["metrics"][0].update({"baseline_high": 1e308})),
            ("inverted", lambda d: d["metrics"][0].update({"baseline_low": 50.0, "baseline_high": 10.0})),
            ("bad_currency", lambda d: d.update({"currency": "GBP"})),
            ("non_usd_gbp_unit", lambda d: d["metrics"][0].update({"unit": "GBP_\u00a3"})),
            ("non_usd_segment_gbp", lambda d: d["segments"][0].update({"segment": "UK Motor \u00a3500"})),
            ("non_usd_segment_eur", lambda d: d["segments"][0].update({"segment": "EU Auto \u20ac200"})),
            ("non_usd_segment_egp", lambda d: d["segments"][0].update({"segment": "Local 500 EGP"})),
            ("percent_over_100_metric", lambda d: d["metrics"][2].update({"ai_high": 999999.0})),
            ("percent_over_100_segment", lambda d: d["segments"][0].update({"ai_containment_pct": 150})),
            ("xss_script_title", lambda d: d.update({"title": "Benchmarks <script>alert(1)</script>"})),
            ("xss_close_script_notes", lambda d: d["metrics"][0].update({"notes": "Test </script><script>alert(1)</script>"})),
            ("xss_svg_onload_label", lambda d: d["metrics"][0].update({"label": "<svg onload=alert(1)>"})),
            ("xss_img_onerror_segment", lambda d: d["segments"][0].update({"segment": "<img src=x onerror=alert(1)>"})),
            ("xss_event_handler_attr", lambda d: d["metrics"][0].update({"notes": "foo onerror=alert(1)"})),
            ("xss_extra_field", lambda d: d.update({"extra_meta": "<!-- comment -->"})),
            ("formula_injection_in_notes", lambda d: d["metrics"][0].update({"notes": "=cmd|' /C calc'!A0"})),
            ("bare_https_scheme_no_host", lambda d: d.update({"interactive_calculator_url": "https://"})),
            ("https_no_dot_host", lambda d: d.update({"embed_url": "https://localhost/embed/"})),
            ("https_localhost_localdomain_guide", lambda d: d.update({"guides": ["https://localhost.localdomain/guide/"]})),
            ("https_imds_aws_guide", lambda d: d.update({"guides": ["https://169.254.169.254/latest/meta-data/"]})),
            ("https_imds_gcp_guide", lambda d: d.update({"guides": ["https://metadata.google.internal/computeMetadata/v1/"]})),
            ("https_imds_azure_guide", lambda d: d.update({"guides": ["https://metadata.azure.com/metadata/instance"]})),
            ("https_loopback_127_guide", lambda d: d.update({"guides": ["https://127.0.0.1/admin/"]})),
            ("https_loopback_127_0_0_2_calc", lambda d: d.update({"interactive_calculator_url": "https://127.0.0.2/"})),
            ("https_rebinding_nip_io_guide", lambda d: d.update({"guides": ["https://169.254.169.254.nip.io/meta/"]})),
            ("https_rebinding_rbndr_embed", lambda d: d.update({"embed_url": "https://7f000001.a9fea9fe.rbndr.us/embed/"})),
            ("http_url", lambda d: d.update({"embed_url": "http://fnolagent.com/embed/"})),
            ("http_guide", lambda d: d.update({"guides": ["http://fnolagent.com/guide/"]})),
            ("bad_segment_type", lambda d: d.update({"segments": ["not-a-dict"]})),
            ("empty_metric_label", lambda d: d["metrics"][0].update({"label": "   "})),
            ("empty_title", lambda d: d.update({"title": ""})),
        ):
            bad = json.loads(json.dumps(sample))
            mut(bad)
            pf = tdir / f"{label}.json"
            pf.write_text(json.dumps(bad), encoding="utf-8")
            eb, _ = vb.validate_dataset(pf)
            if not eb:
                fails.append(f"ADVERSARIAL: {label} case was not rejected")

        # 3c2. Duplicate dataset_id across two JSON files
        dup_dir = tdir / "dup_ds_id"
        dup_dir.mkdir()
        (dup_dir / "a.json").write_text(json.dumps(sample), encoding="utf-8")
        (dup_dir / "b.json").write_text(json.dumps(sample), encoding="utf-8")
        lines = (REPO_ROOT / "benchmarks" / "summary_2026.csv").read_text(encoding="utf-8").splitlines()
        fnol_base = [lines[0]] + [ln for ln in lines[1:] if ln.startswith("fnol_us_pc_2026,")]
        (dup_dir / "summary_2026.csv").write_text("\n".join(fnol_base) + "\n", encoding="utf-8")
        if not any("duplicate dataset_id" in e for e in vb.validate_directory(dup_dir)):
            fails.append("ADVERSARIAL: duplicate dataset_id across JSON files was not rejected")

        # 3d. Adversarial CSV checks (duplicate row, corrupted unit, corrupted label, extra col formula injection, formula cell, XSS cell)
        for csv_case in ("duplicate_row", "bad_unit", "bad_label", "extra_col_formula", "formula_in_label", "xss_in_label"):
            cdir = tdir / f"csv_{csv_case}"
            cdir.mkdir()
            (cdir / "fnol_us_pc_2026.json").write_text(json.dumps(sample), encoding="utf-8")
            fnol_lines = list(fnol_base)
            if csv_case == "duplicate_row":
                fnol_lines.append(fnol_lines[1])
            elif csv_case == "bad_unit":
                fnol_lines[1] = fnol_lines[1].replace(",minutes,", ",hours,")
            elif csv_case == "bad_label":
                fnol_lines[1] = fnol_lines[1].replace("Average FNOL Intake Handle Time", "Tampered Label")
            elif csv_case == "extra_col_formula":
                fnol_lines[1] = fnol_lines[1] + ",=1+1"
            elif csv_case == "formula_in_label":
                fnol_lines[1] = fnol_lines[1].replace("Average FNOL Intake Handle Time", "@SUM(1+1)")
            elif csv_case == "xss_in_label":
                fnol_lines[1] = fnol_lines[1].replace("Average FNOL Intake Handle Time", "<script>alert(1)</script>")
            (cdir / "summary_2026.csv").write_text("\n".join(fnol_lines) + "\n", encoding="utf-8")
            ec = vb.validate_directory(cdir)
            if not ec:
                fails.append(f"ADVERSARIAL_CSV: {csv_case} was not rejected")

    # 4. Optional live link HTTP 200 verification
    if check_live_links:
        urls: set[str] = set()
        for jf in (REPO_ROOT / "benchmarks").glob("*.json"):
            d = json.loads(jf.read_text(encoding="utf-8"))
            urls.add(d["interactive_calculator_url"])
            urls.add(d["embed_url"])
            for g in d.get("guides") or []:
                urls.add(g)
        for u in sorted(urls):
            req = urllib.request.Request(u, headers={"User-Agent": "BenchmarksQA/1.0"})
            try:
                with urllib.request.urlopen(req, timeout=15) as r:
                    if r.status != 200:
                        fails.append(f"LIVE_LINK HTTP {r.status}: {u}")
            except Exception as ex:
                fails.append(f"LIVE_LINK ERR ({ex}): {u}")

    if fails:
        for f in fails:
            print("FAIL:", f)
        return 1
    print(f"EXTREME_BENCHMARKS_QA_PASS (0 defects, live_links={check_live_links})")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check-live-links", action="store_true")
    args = ap.parse_args()
    raise SystemExit(run_qa(check_live_links=args.check_live_links))
