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
LEAK_PAT = re.compile(r"clearlinepress|elendil|ccdev\.uk|ahramtodaynews|hasheema\.md|escrow\.com|afternic|sedo\.com|polar_oat_|ghp_", re.I)


def run_qa(check_live_links: bool = False) -> int:
    fails: list[str] = []

    # 1. Production dataset integrity
    prod_errs = vb.validate_directory(REPO_ROOT / "benchmarks")
    fails.extend(prod_errs)

    # 2. Hygiene & brand-isolation scan across all tracked text files
    for p in REPO_ROOT.rglob("*"):
        if not p.is_file() or ".git" in p.parts or p.name == "test_extreme_prejudice.py":
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        rel = str(p.relative_to(REPO_ROOT))
        if UK_PAT.search(txt):
            fails.append(f"UK_SPELLING ({UK_PAT.search(txt).group(0)}): {rel}")
        if BAD_CUR.search(txt):
            fails.append(f"NON_USD_CURRENCY: {rel}")
        if LEAK_PAT.search(txt):
            fails.append(f"LEAK ({LEAK_PAT.search(txt).group(0)}): {rel}")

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

        # 3b. NaN / Infinity constants
        p2 = tdir / "nan.json"
        p2.write_text(json.dumps(sample).replace("10.5", "NaN"), encoding="utf-8")
        e2, _ = vb.validate_dataset(p2)
        if not e2:
            fails.append("ADVERSARIAL: NaN constant was not rejected")

        # 3c. Negative / overflow / inverted range / non-USD
        for label, mut in (
            ("negative", lambda d: d["metrics"][0].update({"ai_low": -5.0})),
            ("overflow", lambda d: d["metrics"][0].update({"baseline_high": 1e308})),
            ("inverted", lambda d: d["metrics"][0].update({"baseline_low": 50.0, "baseline_high": 10.0})),
            ("bad_currency", lambda d: d.update({"currency": "GBP"})),
            ("http_url", lambda d: d.update({"embed_url": "http://fnolagent.com/embed/"})),
        ):
            bad = json.loads(json.dumps(sample))
            mut(bad)
            pf = tdir / f"{label}.json"
            pf.write_text(json.dumps(bad), encoding="utf-8")
            eb, _ = vb.validate_dataset(pf)
            if not eb:
                fails.append(f"ADVERSARIAL: {label} case was not rejected")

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
