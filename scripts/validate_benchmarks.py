#!/usr/bin/env python3
"""
Zero-dependency Python stdlib validator for b2b-ai-roi-benchmarks-2026 JSON & CSV datasets.
Validates schema structure, finite numeric bounds (no NaN/Infinity/negatives), range ordering
(low <= high), USD-only currency, and exact 1:1 reconciliation between JSON files and summary_2026.csv.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path

REQUIRED_TOP = ("dataset_id", "title", "year", "region", "currency", "interactive_calculator_url", "embed_url", "metrics", "segments")
REQUIRED_METRIC = ("id", "label", "unit", "baseline_low", "baseline_high", "ai_low", "ai_high", "notes")
MAX_FILE_BYTES = 2 * 1024 * 1024


def is_valid_num(val: object) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool) and math.isfinite(val) and 0.0 <= float(val) <= 1e9


def is_nonempty_str(val: object) -> bool:
    return isinstance(val, str) and bool(val.strip())


def validate_dataset(path: Path) -> tuple[list[str], dict | None]:
    errors: list[str] = []
    try:
        if path.stat().st_size > MAX_FILE_BYTES:
            return [f"{path.name}: file exceeds {MAX_FILE_BYTES} bytes"], None
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw, parse_constant=lambda c: (_ for _ in ()).throw(ValueError(f"Non-standard JSON constant: {c}")))
    except Exception as exc:
        return [f"{path.name}: invalid JSON ({exc})"], None

    if not isinstance(data, dict):
        return [f"{path.name}: top-level JSON must be an object"], None

    for key in REQUIRED_TOP:
        if key not in data:
            errors.append(f"{path.name}: missing required key '{key}'")

    for sk in ("dataset_id", "title"):
        if not is_nonempty_str(data.get(sk)):
            errors.append(f"{path.name}: '{sk}' must be a non-empty string")

    if data.get("year") != 2026:
        errors.append(f"{path.name}: year must be 2026")
    if data.get("region") != "US":
        errors.append(f"{path.name}: region must be 'US'")
    if data.get("currency") != "USD":
        errors.append(f"{path.name}: currency must be 'USD'")

    for url_key in ("interactive_calculator_url", "embed_url"):
        u = data.get(url_key)
        if not isinstance(u, str) or not u.startswith("https://") or any(c.isspace() for c in u):
            errors.append(f"{path.name}: {url_key} must be a valid https:// URL")

    if "guides" in data:
        guides = data.get("guides")
        if not isinstance(guides, list) or len(guides) < 1:
            errors.append(f"{path.name}: guides must be a non-empty list of https:// URLs")
        else:
            for gidx, g in enumerate(guides):
                if not isinstance(g, str) or not g.startswith("https://") or any(c.isspace() for c in g):
                    errors.append(f"{path.name}: guides[{gidx}] must be a valid https:// URL: {g!r}")

    metrics = data.get("metrics")
    if not isinstance(metrics, list) or len(metrics) < 1:
        errors.append(f"{path.name}: metrics must be a non-empty list")
    else:
        seen_ids: set[str] = set()
        for idx, m in enumerate(metrics):
            if not isinstance(m, dict):
                errors.append(f"{path.name}: metrics[{idx}] must be an object")
                continue
            for rk in REQUIRED_METRIC:
                if rk not in m:
                    errors.append(f"{path.name}: metrics[{idx}] missing '{rk}'")
            for sk in ("id", "label", "unit", "notes"):
                if not is_nonempty_str(m.get(sk)):
                    errors.append(f"{path.name}: metrics[{idx}].{sk} must be a non-empty string")
            mid = str(m.get("id") or "").strip()
            if not mid or mid in seen_ids:
                errors.append(f"{path.name}: duplicate or empty metric id '{mid}'")
            seen_ids.add(mid)
            for nk in ("baseline_low", "baseline_high", "ai_low", "ai_high"):
                if not is_valid_num(m.get(nk)):
                    errors.append(f"{path.name}: metrics[{idx}].{nk} out of finite non-negative bounds: {m.get(nk)!r}")
            if is_valid_num(m.get("baseline_low")) and is_valid_num(m.get("baseline_high")):
                if float(m["baseline_low"]) > float(m["baseline_high"]):
                    errors.append(f"{path.name}: metrics[{idx}] baseline_low > baseline_high")
            if is_valid_num(m.get("ai_low")) and is_valid_num(m.get("ai_high")):
                if float(m["ai_low"]) > float(m["ai_high"]):
                    errors.append(f"{path.name}: metrics[{idx}] ai_low > ai_high")

    segments = data.get("segments")
    if not isinstance(segments, list) or len(segments) < 1:
        errors.append(f"{path.name}: segments must be a non-empty list")
    else:
        for sidx, seg in enumerate(segments):
            if not isinstance(seg, dict) or len(seg) < 2:
                errors.append(f"{path.name}: segments[{sidx}] must be an object with at least 2 fields")
                continue
            for sk, sv in seg.items():
                if not is_nonempty_str(sk):
                    errors.append(f"{path.name}: segments[{sidx}] has empty key")
                if isinstance(sv, str):
                    if not sv.strip():
                        errors.append(f"{path.name}: segments[{sidx}].{sk} cannot be empty string")
                elif not is_valid_num(sv):
                    errors.append(f"{path.name}: segments[{sidx}].{sk} must be non-empty string or finite non-negative number")

    return errors, data


def validate_directory(bench_dir: Path) -> list[str]:
    errors: list[str] = []
    json_files = sorted(bench_dir.glob("*.json"))
    if not json_files:
        return [f"No JSON benchmark files found in {bench_dir}"]

    expected_rows: dict[tuple[str, str], dict] = {}
    for jf in json_files:
        errs, data = validate_dataset(jf)
        errors.extend(errs)
        if data and not errs:
            for m in data["metrics"]:
                expected_rows[(data["dataset_id"], m["id"])] = {
                    "label": m["label"],
                    "unit": m["unit"],
                    "baseline_low": float(m["baseline_low"]),
                    "baseline_high": float(m["baseline_high"]),
                    "ai_low": float(m["ai_low"]),
                    "ai_high": float(m["ai_high"]),
                    "calculator_url": data["interactive_calculator_url"],
                }

    csv_path = bench_dir / "summary_2026.csv"
    if not csv_path.exists():
        errors.append("Missing benchmarks/summary_2026.csv")
        return errors
    if csv_path.stat().st_size > MAX_FILE_BYTES:
        errors.append(f"summary_2026.csv exceeds {MAX_FILE_BYTES} bytes")
        return errors

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        seen_csv: set[tuple[str, str]] = set()
        for row_num, row in enumerate(reader, start=2):
            key = (row.get("dataset_id", ""), row.get("metric_id", ""))
            if key in seen_csv:
                errors.append(f"summary_2026.csv line {row_num}: duplicate key {key}")
                continue
            if key not in expected_rows:
                errors.append(f"summary_2026.csv line {row_num}: unexpected key {key}")
                continue
            seen_csv.add(key)
            exp = expected_rows[key]
            if row.get("label") != exp["label"]:
                errors.append(f"summary_2026.csv line {row_num}: label mismatch ({row.get('label')!r} != {exp['label']!r})")
            if row.get("unit") != exp["unit"]:
                errors.append(f"summary_2026.csv line {row_num}: unit mismatch ({row.get('unit')!r} != {exp['unit']!r})")
            for fld in ("baseline_low", "baseline_high", "ai_low", "ai_high"):
                try:
                    val = float(row[fld])
                except Exception:
                    errors.append(f"summary_2026.csv line {row_num}: invalid float in {fld}")
                    continue
                if not math.isfinite(val) or abs(val - exp[fld]) > 1e-6:
                    errors.append(f"summary_2026.csv line {row_num}: mismatch on {fld} ({val} != {exp[fld]})")
            if row.get("calculator_url") != exp["calculator_url"]:
                errors.append(f"summary_2026.csv line {row_num}: calculator_url mismatch")

    missing = set(expected_rows.keys()) - seen_csv
    if missing:
        errors.append(f"summary_2026.csv missing metrics: {sorted(missing)}")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(Path(__file__).resolve().parent.parent / "benchmarks"))
    args = ap.parse_args()
    errs = validate_directory(Path(args.dir))
    if errs:
        for e in errs:
            print("FAIL:", e)
        return 1
    print(f"BENCHMARKS_VALIDATED_OK ({args.dir})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
