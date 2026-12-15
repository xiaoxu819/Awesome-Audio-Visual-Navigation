#!/usr/bin/env python3
"""
Dynamic derivation and verification script for the 52-study Core Embodied AVN
strict four-criterion real-robot evaluation and autonomous stopping audit.

Usage (from the unpacked archive root):
  python -I -B scripts/reproduce_core_strict_criteria.py

Standard library only; zero network access; zero hardcoded A36 or pre-written strict flags.
"""

from __future__ import annotations

import collections
import csv
import sys
from pathlib import Path


def parse_bool(val: str, field_name: str, context: str) -> bool:
    if val == "True":
        return True
    if val == "False":
        return False
    raise AssertionError(f"Invalid boolean {val!r} in {field_name} ({context})")


def is_protocol_strict4(proto: dict[str, object]) -> bool:
    return bool(
        proto["c1"]
        and proto["c2"]
        and (proto["c3_status"] == "Confirmed")
        and proto["c4"]
    )


def is_protocol_strict_learned(proto: dict[str, object]) -> bool:
    return bool(is_protocol_strict4(proto) and proto["stop_type"] == "Learned")


def failed_criteria_for_protocol(proto: dict[str, object]) -> list[str]:
    reasons: list[str] = []
    if not proto["c1"]:
        reasons.append(f"C1(online_real_loop={proto['c1']})")
    if not proto["c2"]:
        reasons.append(f"C2(online_spatial_audio={proto['c2']})")
    if proto["c3_status"] != "Confirmed":
        reasons.append(f"C3(stop_status={proto['c3_status']})")
    if not proto["c4"]:
        reasons.append(f"C4(quant_real_sr={proto['c4']})")
    return reasons


def evaluate_core_protocols(
    core_rows: list[dict[str, str]],
    pm_rows: list[dict[str, str]],
    cmap_rows: list[dict[str, str]],
) -> dict[str, object]:
    block_i_pm = {r["cat_id"]: r for r in pm_rows if r["category_code"] == "A"}
    cmap_by_pid = {r["CorpusID"]: r for r in cmap_rows}

    assert len(block_i_pm) == 52, f"Expected 52 Block I studies in master index, got {len(block_i_pm)}"
    assert "strict_4criteria_pass" not in core_rows[0], (
        "Pre-written strict boolean column must not exist in core_52_protocols_evidence.csv"
    )

    seen_proto_ids: set[str] = set()
    by_cat: dict[str, list[dict[str, object]]] = collections.defaultdict(list)

    for row in core_rows:
        pid_proto = row["protocol_id"].strip()
        assert pid_proto and pid_proto not in seen_proto_ids, f"Duplicate/empty protocol_id: {pid_proto!r}"
        seen_proto_ids.add(pid_proto)

        cid = row["cat_id"].strip()
        assert cid in block_i_pm, f"cat_id {cid!r} in core_52_protocols_evidence.csv is not a Block I study"
        pm = block_i_pm[cid]

        assert row["paper_id"] == pm["paper_id"], f"paper_id mismatch on {pid_proto}: {row['paper_id']} != {pm['paper_id']}"
        assert row["bib_key"] == pm["bib_key"], f"bib_key mismatch on {pid_proto}: {row['bib_key']} != {pm['bib_key']}"
        assert row["evidence_level"] == pm["evidence_level"], f"evidence_level mismatch on {pid_proto}"
        assert row["physical_tier"] == pm["physical_tier"], f"physical_tier mismatch on {pid_proto}"

        cm = cmap_by_pid.get(pm["paper_id"])
        assert cm is not None, f"{pm['paper_id']} missing from citation_mapping_table_308.csv"
        assert cm["CitedIn_Main"] == "Yes" and cm["CitedIn_SM"] == "Yes", (
            f"Expected Block I study {cid}/{pm['paper_id']} to be cited in both Main and SM"
        )

        quant_hw = parse_bool(row["quant_real_robot"], "quant_real_robot", pid_proto)
        c1 = parse_bool(row["c1_online_real_loop"], "c1_online_real_loop", pid_proto)
        c2 = parse_bool(row["c2_online_spatial_audio"], "c2_online_spatial_audio", pid_proto)
        c4 = parse_bool(row["c4_quant_real_sr"], "c4_quant_real_sr", pid_proto)
        c3_status = row["c3_autonomous_stop_status"].strip()
        stop_type = row["stop_type"].strip()
        assert c3_status, f"Empty c3_autonomous_stop_status on {pid_proto}"
        assert stop_type, f"Empty stop_type on {pid_proto}"

        # Enforce logical invariants on raw C-conditions (preventing sim-confirmed / real-contradiction bugs)
        if not c1:
            assert not quant_hw, f"{pid_proto}: quant_real_robot cannot be True when c1_online_real_loop is False"
            assert c3_status != "Confirmed", (
                f"{pid_proto}: c3_autonomous_stop_status cannot be 'Confirmed' when c1_online_real_loop is False"
            )
            assert not c4, f"{pid_proto}: c4_quant_real_sr cannot be True when c1_online_real_loop is False"
        if c3_status == "Confirmed":
            assert c1, f"{pid_proto}: Confirmed c3 requires c1_online_real_loop=True"
            assert stop_type in ("Learned", "Rule-based"), (
                f"{pid_proto}: Confirmed c3 requires stop_type in {{'Learned', 'Rule-based'}}, got {stop_type!r}"
            )
        if c3_status == "Unreported":
            assert stop_type.startswith("Unreported"), (
                f"{pid_proto}: Unreported c3 must keep stop_type starting with 'Unreported', got {stop_type!r}"
            )

        by_cat[cid].append({
            "protocol_id": pid_proto,
            "paper_id": pm["paper_id"],
            "cat_id": cid,
            "bib_key": pm["bib_key"],
            "corpus_origin": row["corpus_origin"].strip(),
            "evidence_level": pm["evidence_level"],
            "physical_tier": pm["physical_tier"],
            "quant_hw": quant_hw,
            "c1": c1,
            "c2": c2,
            "c3_status": c3_status,
            "c4": c4,
            "stop_type": stop_type,
        })

    assert set(by_cat.keys()) == set(block_i_pm.keys()), (
        f"Block I study coverage mismatch: missing={set(block_i_pm) - set(by_cat)}, extra={set(by_cat) - set(block_i_pm)}"
    )

    # Study-level dynamic aggregation (never summing protocols directly)
    study_records: list[dict[str, object]] = []
    for cid in sorted(by_cat.keys(), key=lambda x: int(x[1:])):
        protos = by_cat[cid]
        pm = block_i_pm[cid]
        has_quant_hw = any(bool(p["quant_hw"]) for p in protos)
        assert has_quant_hw == (pm["physical_tier"] in ("T1", "T2")), (
            f"Study {cid}: quant_real_robot ({has_quant_hw}) disagrees with physical_tier ({pm['physical_tier']})"
        )

        # Strict four criteria must hold simultaneously on the SAME protocol
        passing_protos = [p for p in protos if is_protocol_strict4(p)]
        learned_protos = [p for p in protos if is_protocol_strict_learned(p)]

        study_records.append({
            "cat_id": cid,
            "paper_id": pm["paper_id"],
            "bib_key": pm["bib_key"],
            "corpus_origin": protos[0]["corpus_origin"],
            "evidence_level": pm["evidence_level"],
            "physical_tier": pm["physical_tier"],
            "protocols": protos,
            "has_quant_hw": has_quant_hw,
            "strict4_pass": bool(passing_protos),
            "strict_learned_pass": bool(learned_protos),
            "passing_stop_types": [str(p["stop_type"]) for p in passing_protos],
        })

    return {
        "study_records": study_records,
        "total_studies": len(study_records),
        "total_protocols": len(core_rows),
    }


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    core_path = repo_root / "03_evidence_base" / "core_52_protocols_evidence.csv"
    pm_path = repo_root / "02_catalogs_and_code" / "papers_master_index.csv"
    cmap_path = repo_root / "01_bibliography" / "citation_mapping_table_308.csv"

    assert core_path.is_file(), f"Missing {core_path}"
    assert not core_path.read_bytes().startswith(b"\xef\xbb\xbf"), (
        "core_52_protocols_evidence.csv must be UTF-8 without BOM"
    )

    with core_path.open("r", encoding="utf-8", newline="") as f:
        core_rows = list(csv.DictReader(f))
    with pm_path.open("r", encoding="utf-8-sig", newline="") as f:
        pm_rows = list(csv.DictReader(f))
    with cmap_path.open("r", encoding="utf-8-sig", newline="") as f:
        cmap_rows = list(csv.DictReader(f))

    res = evaluate_core_protocols(core_rows, pm_rows, cmap_rows)
    studies: list[dict[str, object]] = res["study_records"]  # type: ignore[assignment]

    tier_counts = collections.Counter(str(s["physical_tier"]) for s in studies)
    quant_studies = [s for s in studies if s["has_quant_hw"]]
    strict4_studies = [s for s in studies if s["strict4_pass"]]
    learned_studies = [s for s in studies if s["strict_learned_pass"]]

    baseline46 = [s for s in studies if s["corpus_origin"] == "Baseline_Core46"]
    f01_added6 = [s for s in studies if s["corpus_origin"] == "F01_Added"]
    pub_e1e2 = [s for s in studies if s["evidence_level"] in ("E1", "E2")]
    excl_e3a = [s for s in studies if s["evidence_level"] != "E3a"]

    assert len(studies) == 52 and len(baseline46) == 46 and len(f01_added6) == 6
    assert dict(tier_counts) == {"T1": 6, "T3": 1, "T4": 1, "T5": 44}, dict(tier_counts)
    assert len(quant_studies) == 6
    assert len(strict4_studies) == 1
    assert len(learned_studies) == 0

    print("[OK] Core 52-study strict four-criterion dynamic derivation passed:")
    print(f"  - Core studies: {len(studies)} (Baseline_Core46={len(baseline46)} + F01_Added={len(f01_added6)}), total protocols={res['total_protocols']}")
    print(f"  - Core physical tiers: T1={tier_counts.get('T1', 0)}, T2={tier_counts.get('T2', 0)}, T3={tier_counts.get('T3', 0)}, T4={tier_counts.get('T4', 0)}, T5={tier_counts.get('T5', 0)}")
    print(f"  - Quantitative real-robot studies (T1+T2): {len(quant_studies)}/{len(studies)} ({[s['cat_id'] for s in quant_studies]})")
    print(
        f"  - Strict 4-criteria confirmed (same-protocol C1..C4): {len(strict4_studies)}/{len(studies)} "
        f"({[(s['cat_id'], s['passing_stop_types']) for s in strict4_studies]})"
    )
    print(f"  - Strict 4-criteria + learned Stop: {len(learned_studies)}/{len(studies)}")
    print("  - Dynamic exclusion audit for non-passing quantitative real-robot studies:")
    for s in quant_studies:
        if not s["strict4_pass"]:
            real_ps = [p for p in s["protocols"] if p["c1"]]  # type: ignore[index]
            for rp in real_ps:
                print(f"      * {s['cat_id']} ({rp['protocol_id']}): failed {', '.join(failed_criteria_for_protocol(rp))}")
    print(
        f"  - Sensitivity slices: Baseline46 quant={sum(1 for s in baseline46 if s['has_quant_hw'])}/{len(baseline46)} "
        f"(strict4={sum(1 for s in baseline46 if s['strict4_pass'])}); "
        f"Formal E1+E2 quant={sum(1 for s in pub_e1e2 if s['has_quant_hw'])}/{len(pub_e1e2)} "
        f"(strict4={sum(1 for s in pub_e1e2 if s['strict4_pass'])}); "
        f"Excl. E3a quant={sum(1 for s in excl_e3a if s['has_quant_hw'])}/{len(excl_e3a)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
