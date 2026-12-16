#!/usr/bin/env python3
"""
Dynamic derivation and verification script for the 52-study Core Embodied AVN
strict four-criterion real-robot evaluation and autonomous stopping audit.

Usage (from the unpacked archive root):
  python -I -B scripts/reproduce_core_strict_criteria.py
  python -I -B scripts/reproduce_core_strict_criteria.py --run-counterexamples

Standard library only; zero network access; zero hardcoded A36 or pre-written strict flags.
"""

from __future__ import annotations

import argparse
import collections
import copy
import csv
import sys
from pathlib import Path

C2_STATUS_REAL = {"Confirmed", "Confirmed_Absent", "Unconfirmed"}
C2_STATUS_NON_REAL = {
    "Not applicable (Sim-only)",
    "Not applicable (Virtual replay)",
    "Not applicable (Offline QA)",
    "Unconfirmed",
}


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
        c2_stat = proto.get("c2_status", "Unknown")
        reasons.append(f"C2({c2_stat}, online_spatial_audio={proto['c2']})")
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
    assert core_rows, "core_52_protocols_evidence.csv is empty"
    assert "strict_4criteria_pass" not in core_rows[0], (
        "Pre-written strict boolean column must not exist in core_52_protocols_evidence.csv"
    )
    assert "c2_evidence_status" in core_rows[0], (
        "Required column c2_evidence_status is missing from core_52_protocols_evidence.csv"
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
        c2_status = row["c2_evidence_status"].strip()
        c4 = parse_bool(row["c4_quant_real_sr"], "c4_quant_real_sr", pid_proto)
        c3_status = row["c3_autonomous_stop_status"].strip()
        stop_type = row["stop_type"].strip()
        assert c2_status, f"Empty c2_evidence_status on {pid_proto}"
        assert c3_status, f"Empty c3_autonomous_stop_status on {pid_proto}"
        assert stop_type, f"Empty stop_type on {pid_proto}"

        # Enforce closed-set c2_evidence_status and strict real-robot iff invariant
        if c1:
            assert c2_status in C2_STATUS_REAL, (
                f"{pid_proto}: invalid c2_evidence_status {c2_status!r} for c1=True; expected one of {sorted(C2_STATUS_REAL)}"
            )
            assert c2 == (c2_status == "Confirmed"), (
                f"{pid_proto}: c2_online_spatial_audio={c2} violates iff (c2_evidence_status=='Confirmed', got {c2_status!r}) under c1=True"
            )
        else:
            assert c2_status in C2_STATUS_NON_REAL, (
                f"{pid_proto}: invalid c2_evidence_status {c2_status!r} for c1=False; expected one of {sorted(C2_STATUS_NON_REAL)}"
            )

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
            "c2_status": c2_status,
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


def run_counterexamples(
    core_rows: list[dict[str, str]],
    pm_rows: list[dict[str, str]],
    cmap_rows: list[dict[str, str]],
) -> None:
    print("\n=== RUNNING CORE PROTOCOL COUNTEREXAMPLE TESTS (4 STRUCTURAL CHECKS, IN-MEMORY ONLY) ===")

    def find_row(rows: list[dict[str, str]], proto_id: str) -> dict[str, str]:
        matches = [r for r in rows if r["protocol_id"] == proto_id]
        assert len(matches) == 1, f"Expected single row for {proto_id}, got {len(matches)}"
        return matches[0]

    def by_cat_map(res_obj: dict[str, object]) -> dict[str, dict[str, object]]:
        recs: list[dict[str, object]] = res_obj["study_records"]  # type: ignore[assignment]
        return {str(s["cat_id"]): s for s in recs}

    # Counterexample 1: Cross-protocol splicing must NOT pass (A50_AG has C1^C4, A50_ED has C1^C3; give both C2=Confirmed)
    ce1 = copy.deepcopy(core_rows)
    for pid in ("F02-A50-REAL_AG", "F02-A50-REAL_ED"):
        row = find_row(ce1, pid)
        row["c2_online_spatial_audio"] = "True"
        row["c2_evidence_status"] = "Confirmed"
    res1 = evaluate_core_protocols(ce1, pm_rows, cmap_rows)
    m1 = by_cat_map(res1)
    strict4_1 = [str(s["cat_id"]) for s in res1["study_records"] if s["strict4_pass"]]  # type: ignore[attr-defined]
    assert not m1["A50"]["strict4_pass"], "CE-1 failed: A50 spliced across AG and ED must NOT pass strict4"
    assert not m1["A50"]["strict_learned_pass"]
    assert strict4_1 == ["A36"], f"CE-1 failed: expected ['A36'], got {strict4_1}"
    print("[PASS CE-1] Cross-protocol splicing (A50_AG C1^C2^C4 + A50_ED C1^C2^C3) rejected; strict4_studies=['A36']")

    # Counterexample 2: Dual passing protocols within the same study (A50) count as only 1 additional study
    ce2 = copy.deepcopy(core_rows)
    for pid in ("F02-A50-REAL_AG", "F02-A50-REAL_ED"):
        row = find_row(ce2, pid)
        row["c2_online_spatial_audio"] = "True"
        row["c2_evidence_status"] = "Confirmed"
        row["c3_autonomous_stop_status"] = "Confirmed"
        row["stop_type"] = "Rule-based"
        row["c4_quant_real_sr"] = "True"
    res2 = evaluate_core_protocols(ce2, pm_rows, cmap_rows)
    m2 = by_cat_map(res2)
    strict4_2 = [str(s["cat_id"]) for s in res2["study_records"] if s["strict4_pass"]]  # type: ignore[attr-defined]
    assert m2["A50"]["strict4_pass"] and m2["A50"]["passing_stop_types"] == ["Rule-based", "Rule-based"]
    assert strict4_2 == ["A36", "A50"], f"CE-2 failed: expected ['A36', 'A50'], got {strict4_2}"
    print("[PASS CE-2] Same-study dual passing protocols (A50_AG & A50_ED) deduplicated to 1 study; strict4_studies=['A36', 'A50']")

    # Counterexample 3: Passing Rule-based protocol + failing Learned protocol on same study -> strict4=True, learned=False
    ce3 = copy.deepcopy(core_rows)
    ag3 = find_row(ce3, "F02-A50-REAL_AG")
    ag3["c2_online_spatial_audio"] = "True"
    ag3["c2_evidence_status"] = "Confirmed"
    ag3["c3_autonomous_stop_status"] = "Confirmed"
    ag3["stop_type"] = "Learned"
    ag3["c4_quant_real_sr"] = "False"
    ed3 = find_row(ce3, "F02-A50-REAL_ED")
    ed3["c2_online_spatial_audio"] = "True"
    ed3["c2_evidence_status"] = "Confirmed"
    ed3["c3_autonomous_stop_status"] = "Confirmed"
    ed3["stop_type"] = "Rule-based"
    ed3["c4_quant_real_sr"] = "True"
    res3 = evaluate_core_protocols(ce3, pm_rows, cmap_rows)
    m3 = by_cat_map(res3)
    learned_3 = [str(s["cat_id"]) for s in res3["study_records"] if s["strict_learned_pass"]]  # type: ignore[attr-defined]
    assert m3["A50"]["strict4_pass"] is True
    assert m3["A50"]["passing_stop_types"] == ["Rule-based"]
    assert m3["A50"]["strict_learned_pass"] is False
    assert learned_3 == [], f"CE-3 failed: expected [], got {learned_3}"
    print("[PASS CE-3] Passing Rule-based + failing Learned protocol on same study yields strict4_pass=True, strict_learned_pass=False")

    # Counterexample 4: (i) A32 false-positive guard under C1=True & C3=Confirmed (Rule-based); (ii) Unconfirmed override raises AssertionError
    res_base = evaluate_core_protocols(copy.deepcopy(core_rows), pm_rows, cmap_rows)
    m_base = by_cat_map(res_base)
    a32_rec = m_base["A32"]
    a32_protos: list[dict[str, object]] = a32_rec["protocols"]  # type: ignore[assignment]
    assert len(a32_protos) == 1
    assert a32_protos[0]["c1"] is True and a32_protos[0]["c3_status"] == "Confirmed" and a32_protos[0]["stop_type"] == "Rule-based"
    assert a32_protos[0]["c2"] is False and a32_protos[0]["c2_status"] == "Confirmed_Absent" and a32_protos[0]["c4"] is False
    assert a32_rec["strict4_pass"] is False, "CE-4a failed: A32 must remain strict4_pass=False"

    ce4b = copy.deepcopy(core_rows)
    a47_ag = find_row(ce4b, "F02-A47-REAL_AG")
    assert a47_ag["c2_evidence_status"] == "Unconfirmed"
    a47_ag["c2_online_spatial_audio"] = "True"
    try:
        evaluate_core_protocols(ce4b, pm_rows, cmap_rows)
    except AssertionError as exc:
        print(f"[PASS CE-4] A32 false-positive guard held; Unconfirmed->True override rejected: {exc}")
        return
    raise RuntimeError("CE-4b failed: setting c2_online_spatial_audio=True on Unconfirmed c1=True row did not raise AssertionError")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify 52-study / 62-protocol strict C1-C4 real-robot criteria.")
    parser.add_argument(
        "--run-counterexamples",
        action="store_true",
        help="Run 4 in-memory structural counterexample checks after positive verification.",
    )
    args = parser.parse_args()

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
    if args.run_counterexamples:
        run_counterexamples(core_rows, pm_rows, cmap_rows)
        print("[OK] All 4 core-protocol structural counterexample checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
