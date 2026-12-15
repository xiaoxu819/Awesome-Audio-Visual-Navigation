#!/usr/bin/env python3
"""
Cross-taxonomy reproducibility script for the fixed 12 audio-goal navigation studies
compared between Ieong & Tang (2025, P297/F18) Table 6 and this survey's Block I (A01-A52).

Usage (from the unpacked archive root):
  python -I -B scripts/reproduce_cross_taxonomy.py
  python -I -B scripts/reproduce_cross_taxonomy.py --run-counterexamples

Standard library only; zero network access; zero hardcoded private paths.
"""

from __future__ import annotations

import argparse
import collections
import copy
import csv
import sys
from pathlib import Path

# Independent primary-source curated Table 6 identity specification from P297 (Ieong & Tang, 2025, p. 13 Table 6).
# Keys by p297_ref_num so legitimate row permutations remain valid while any identity/domain/cat_id swap fails.
P297_TABLE6_SPEC: dict[int, dict[str, str]] = {
    32: {"p297_method": "VAR", "p297_domain": "latent map", "p297_year": "2020", "p297_venue": "ICRA", "cat_id": "A01"},
    184: {"p297_method": "AV-WaN", "p297_domain": "latent map", "p297_year": "2021", "p297_venue": "ICLR", "cat_id": "A03"},
    185: {"p297_method": "AFP", "p297_domain": "latent map", "p297_year": "2024", "p297_venue": "IROS", "cat_id": "A36"},
    33: {"p297_method": "SAVi", "p297_domain": "Implicit Representation", "p297_year": "2021", "p297_venue": "CVPR", "cat_id": "A04"},
    186: {"p297_method": "SAAVN", "p297_domain": "Implicit Representation", "p297_year": "2022", "p297_venue": "ICLR", "cat_id": "A09"},
    34: {"p297_method": "AVLEN", "p297_domain": "Implicit Representation", "p297_year": "2022", "p297_venue": "NeurIPS", "cat_id": "A31"},
    187: {"p297_method": "ORAN", "p297_domain": "Implicit Representation", "p297_year": "2023", "p297_venue": "ICCV", "cat_id": "A14"},
    35: {"p297_method": "CATCH", "p297_domain": "Implicit Representation", "p297_year": "2023", "p297_venue": "IEEE", "cat_id": "A11"},
    188: {"p297_method": "SDM", "p297_domain": "Implicit Representation", "p297_year": "2023", "p297_venue": "ICRA", "cat_id": "A13"},
    189: {"p297_method": "CAVEN", "p297_domain": "Implicit Representation", "p297_year": "2024", "p297_venue": "AAAI", "cat_id": "A34"},
    190: {"p297_method": "AVLMaps", "p297_domain": "CLIP Embedding", "p297_year": "2023", "p297_venue": "ISER", "cat_id": "A33"},
    36: {"p297_method": "RILA", "p297_domain": "Linguistic", "p297_year": "2024", "p297_venue": "CVPR", "cat_id": "A35"},
}

EXPECTED_DISCREPANCY_REFS = {184, 185, 186, 35, 188, 190}


def parse_bool(val: str, field_name: str) -> bool:
    if val == "True":
        return True
    if val == "False":
        return False
    raise AssertionError(f"Invalid boolean string {val!r} in {field_name}")


def evaluate_cross_taxonomy(
    ct_rows: list[dict[str, str]],
    pm_by_cat: dict[str, dict[str, str]],
    cmap_by_pid: dict[str, dict[str, str]],
    core_by_proto: dict[str, dict[str, str]],
) -> dict[str, object]:
    assert len(ct_rows) == 12, f"Expected exactly 12 Table 6 rows, got {len(ct_rows)}"

    seen_row_ids: set[str] = set()
    seen_refs: set[int] = set()
    seen_cats: set[str] = set()
    seen_protos: set[str] = set()
    joined: list[dict[str, object]] = []

    for row in ct_rows:
        row_id = row["row_id"].strip()
        assert row_id and row_id not in seen_row_ids, f"Duplicate or empty row_id: {row_id!r}"
        seen_row_ids.add(row_id)

        ref_num = int(row["p297_ref_num"])
        assert ref_num not in seen_refs, f"Duplicate p297_ref_num: {ref_num}"
        assert ref_num in P297_TABLE6_SPEC, (
            f"Ref [{ref_num}] ({row['p297_method']}) is outside the verified 12-row Table 6 method set"
        )
        seen_refs.add(ref_num)
        spec = P297_TABLE6_SPEC[ref_num]

        # Enforce exact curated 1-to-1 binding between P297 Table 6 reference number and Table 6 identity + cat_id
        for spec_field in ("p297_method", "p297_domain", "p297_year", "p297_venue", "cat_id"):
            got_val = row[spec_field].strip()
            exp_val = spec[spec_field]
            assert got_val == exp_val, (
                f"Table 6 binding mismatch on ref [{ref_num}] field '{spec_field}': "
                f"got {got_val!r}, expected {exp_val!r}"
            )

        cat_id = row["cat_id"].strip()
        assert cat_id.startswith("A"), f"Expected Block I cat_id starting with 'A', got {cat_id}"
        assert cat_id not in seen_cats, f"Duplicate cat_id mapping: {cat_id}"
        seen_cats.add(cat_id)

        # Cross-check against papers_master_index.csv
        assert cat_id in pm_by_cat, f"cat_id {cat_id} missing from papers_master_index.csv"
        pm = pm_by_cat[cat_id]
        assert row["paper_id"] == pm["paper_id"], f"paper_id mismatch on {cat_id}: {row['paper_id']} != {pm['paper_id']}"
        assert row["bib_key"] == pm["bib_key"], (
            f"bib_key mismatch on {cat_id}: {row['bib_key']} != {pm['bib_key']}"
        )
        assert row["corpus_year"] == pm["year"], f"corpus_year mismatch on {cat_id}"
        assert row["corpus_venue"] == pm["venue"], f"corpus_venue mismatch on {cat_id}"
        assert row["evidence_level"] == pm["evidence_level"], f"evidence_level mismatch on {cat_id}"
        assert row["physical_tier"] == pm["physical_tier"], f"physical_tier mismatch on {cat_id}"

        # Cross-check against citation_mapping_table_308.csv
        cm = cmap_by_pid.get(pm["paper_id"])
        assert cm is not None, f"paper_id {pm['paper_id']} missing from citation_mapping_table_308.csv"
        assert cm["CitedIn_Main"] == "Yes" and cm["CitedIn_SM"] == "Yes", (
            f"Expected {cat_id}/{pm['paper_id']} to be cited in both Main and SM"
        )

        # Cross-check against independent core_52_protocols_evidence.csv (primary_task, regimes, C1-C4, stop_type)
        proto_id = row["core_protocol_id"].strip()
        assert proto_id and proto_id not in seen_protos, f"Duplicate or empty core_protocol_id: {proto_id!r}"
        assert proto_id in core_by_proto, f"core_protocol_id {proto_id!r} missing from core_52_protocols_evidence.csv"
        seen_protos.add(proto_id)
        cp = core_by_proto[proto_id]

        assert cp["cat_id"] == cat_id, f"core_protocol_id {proto_id} belongs to {cp['cat_id']}, not {cat_id}"
        assert cp["paper_id"] == pm["paper_id"], f"core_protocol_id {proto_id} paper_id mismatch"
        if pm["physical_tier"] in ("T1", "T2"):
            assert cp["protocol_scope"] == "Real_Robot_Closed_Loop", (
                f"Tier {pm['physical_tier']} study {cat_id} must bind to Real_Robot_Closed_Loop protocol, got {cp['protocol_scope']}"
            )

        for core_field in (
            "primary_task",
            "composable_regimes",
            "quant_real_robot",
            "c1_online_real_loop",
            "c2_online_spatial_audio",
            "c3_autonomous_stop_status",
            "c4_quant_real_sr",
            "stop_type",
        ):
            assert row[core_field].strip() == cp[core_field].strip(), (
                f"Field '{core_field}' mismatch on {cat_id} ({proto_id}): "
                f"cross_taxonomy={row[core_field]!r} != core_52={cp[core_field]!r}"
            )

        quant_hw = parse_bool(row["quant_real_robot"], "quant_real_robot")
        c1 = parse_bool(row["c1_online_real_loop"], "c1_online_real_loop")
        c2 = parse_bool(row["c2_online_spatial_audio"], "c2_online_spatial_audio")
        c3_status = row["c3_autonomous_stop_status"].strip()
        c4 = parse_bool(row["c4_quant_real_sr"], "c4_quant_real_sr")
        stop_type = row["stop_type"].strip()

        # Logical C-condition consistency invariants
        if not c1:
            assert not quant_hw, f"{cat_id}: quant_real_robot cannot be True when c1_online_real_loop=False"
            assert c3_status != "Confirmed", (
                f"{cat_id}: c3_autonomous_stop_status cannot be 'Confirmed' when c1_online_real_loop=False"
            )
            assert not c4, f"{cat_id}: c4_quant_real_sr cannot be True when c1_online_real_loop=False"
        if c3_status == "Confirmed":
            assert c1, f"{cat_id}: Confirmed c3 requires c1_online_real_loop=True"
            assert stop_type in ("Learned", "Rule-based"), (
                f"{cat_id}: Confirmed c3 requires stop_type in {{'Learned', 'Rule-based'}}, got {stop_type!r}"
            )
        if c3_status == "Unreported":
            assert stop_type.startswith("Unreported"), (
                f"{cat_id}: Unreported c3 status must keep stop_type starting with 'Unreported', got {stop_type!r}"
            )
        if stop_type in ("Learned", "Rule-based"):
            assert c3_status == "Confirmed" and c1, (
                f"{cat_id}: stop_type={stop_type!r} requires c1=True and c3_status='Confirmed'"
            )

        calc_strict4 = bool(c1 and c2 and (c3_status == "Confirmed") and c4)
        calc_learned = bool(calc_strict4 and (stop_type == "Learned"))

        csv_strict4 = parse_bool(row["strict_4_confirmed"], "strict_4_confirmed")
        csv_learned = parse_bool(row["strict_learned_confirmed"], "strict_learned_confirmed")
        assert calc_strict4 == csv_strict4, (
            f"strict_4_confirmed mismatch on {cat_id}: computed {calc_strict4} != csv {csv_strict4}"
        )
        assert calc_learned == csv_learned, (
            f"strict_learned_confirmed mismatch on {cat_id}: computed {calc_learned} != csv {csv_learned}"
        )
        assert quant_hw == (pm["physical_tier"] in ("T1", "T2")), (
            f"quant_real_robot mismatch vs physical_tier on {cat_id}"
        )

        disc_flag = parse_bool(row["discrepancy_flag"], "discrepancy_flag")
        disc_note = row["discrepancy_note"].strip()
        assert disc_flag == (disc_note != "None"), (
            f"discrepancy_flag ({disc_flag}) contradicts discrepancy_note ({disc_note!r}) on {cat_id}"
        )
        if cat_id == "A36":
            assert "soundspaces instead of" not in disc_note.lower() and "instead of custom fmm" not in disc_note.lower(), (
                f"False-opposition wording found in discrepancy_note on {cat_id}"
            )

        joined.append({
            **row,
            "ref_num_int": ref_num,
            "quant_hw_bool": quant_hw,
            "c1_bool": c1,
            "c2_bool": c2,
            "c4_bool": c4,
            "strict4_bool": calc_strict4,
            "learned_bool": calc_learned,
            "disc_bool": disc_flag,
        })

    assert seen_refs == set(P297_TABLE6_SPEC.keys()), "Table 6 ref coverage incomplete"

    domain_counts = dict(collections.Counter(str(x["p297_domain"]) for x in joined))
    implicit_tasks = dict(
        collections.Counter(
            str(x["primary_task"])
            for x in joined
            if x["p297_domain"] == "Implicit Representation"
        )
    )
    tier_counts = dict(collections.Counter(str(x["physical_tier"]) for x in joined))
    quant_real_cats = [str(x["cat_id"]) for x in joined if x["quant_hw_bool"]]
    strict4_cats = [str(x["cat_id"]) for x in joined if x["strict4_bool"]]
    learned_cats = [str(x["cat_id"]) for x in joined if x["learned_bool"]]
    disc_refs = [int(x["ref_num_int"]) for x in joined if x["disc_bool"]]

    assert domain_counts == {
        "latent map": 3,
        "Implicit Representation": 7,
        "CLIP Embedding": 1,
        "Linguistic": 1,
    }, f"Unexpected domain distribution: {domain_counts}"
    assert sum(domain_counts.values()) == 12
    assert sum(implicit_tasks.values()) == 7 and len(implicit_tasks) == 5, (
        f"Expected 7 Implicit Representation studies across 5 primary tasks, got {implicit_tasks}"
    )
    assert sorted(implicit_tasks.values(), reverse=True) == [3, 1, 1, 1, 1], (
        f"Unexpected Implicit Representation task partition: {implicit_tasks}"
    )
    assert tier_counts == {"T5": 10, "T1": 2}, f"Unexpected tier counts: {tier_counts}"
    assert set(quant_real_cats) == {"A33", "A36"}, f"Unexpected quant real cats: {quant_real_cats}"
    assert strict4_cats == ["A36"], f"Expected only A36 strict-4 confirmed, got {strict4_cats}"
    assert learned_cats == [], f"Expected 0 confirmed learned Stop, got {learned_cats}"
    assert set(disc_refs) == EXPECTED_DISCREPANCY_REFS, (
        f"Expected discrepancy refs {sorted(EXPECTED_DISCREPANCY_REFS)}, got {sorted(disc_refs)}"
    )

    return {
        "joined": joined,
        "domain_counts": domain_counts,
        "implicit_tasks": implicit_tasks,
        "tier_counts": tier_counts,
        "quant_real_cats": quant_real_cats,
        "strict4_cats": strict4_cats,
        "learned_cats": learned_cats,
        "disc_refs": disc_refs,
    }


def run_counterexamples(
    ct_rows: list[dict[str, str]],
    pm_by_cat: dict[str, dict[str, str]],
    cmap_by_pid: dict[str, dict[str, str]],
    core_by_proto: dict[str, dict[str, str]],
) -> None:
    print("\n=== RUNNING COUNTEREXAMPLE & INVARIANCE TESTS (9 NEGATIVE + 1 POSITIVE PERMUTATION) ===")

    def expect_fail(label: str, mutated_rows: list[dict[str, str]]) -> None:
        try:
            evaluate_cross_taxonomy(mutated_rows, pm_by_cat, cmap_by_pid, core_by_proto)
        except AssertionError as exc:
            print(f"[PASS {label}] Caught: {exc}")
            return
        raise RuntimeError(f"{label} failed to raise AssertionError!")

    # Positive invariance check: reversing row order must STILL pass
    reversed_rows = list(reversed(copy.deepcopy(ct_rows)))
    evaluate_cross_taxonomy(reversed_rows, pm_by_cat, cmap_by_pid, core_by_proto)
    print("[PASS POS-PERM] Valid row permutation passed without false failure")

    # CE-1: Duplicate mapping (duplicate A01 / ref 32 on row 2)
    ce1 = copy.deepcopy(ct_rows)
    ce1[1]["cat_id"] = ce1[0]["cat_id"]
    expect_fail("CE-1 duplicate cat_id", ce1)

    # CE-2: Deleted row (11 rows instead of 12)
    expect_fail("CE-2 deleted row", copy.deepcopy(ct_rows[:-1]))

    # CE-3: Mismatch A04 -> A35 (assign A35's cat_id onto A04 row)
    ce3 = copy.deepcopy(ct_rows)
    for row in ce3:
        if row["cat_id"] == "A04":
            row["cat_id"] = "A35"
            break
    expect_fail("CE-3 A04->A35 mismatch", ce3)

    # CE-4a/4b: Treat [7] SoundSpaces (A02) as a Table 6 method
    pm_a02 = pm_by_cat["A02"]
    ce4a = copy.deepcopy(ct_rows)
    ce4a.append({
        **ct_rows[0],
        "row_id": "13",
        "p297_ref_num": "7",
        "p297_method": "SoundSpaces",
        "cat_id": "A02",
        "paper_id": pm_a02["paper_id"],
        "bib_key": pm_a02["bib_key"],
    })
    expect_fail("CE-4a [7] extra row", ce4a)

    ce4b = copy.deepcopy(ct_rows)
    ce4b[0]["p297_ref_num"] = "7"
    ce4b[0]["p297_method"] = "SoundSpaces"
    ce4b[0]["cat_id"] = "A02"
    ce4b[0]["paper_id"] = pm_a02["paper_id"]
    ce4b[0]["bib_key"] = pm_a02["bib_key"]
    expect_fail("CE-4b [7] substitution", ce4b)

    # CE-5: Treat Unreported A33 stopping criterion as Confirmed
    ce5 = copy.deepcopy(ct_rows)
    for row in ce5:
        if row["cat_id"] == "A33":
            row["c3_autonomous_stop_status"] = "Confirmed"
            break
    expect_fail("CE-5 A33 Unreported->Confirmed", ce5)

    # CE-6 (F08 mutant_a): Swap p297_ref_num between A04 (33) and A09 (186) while preserving totals
    ce6 = copy.deepcopy(ct_rows)
    for row in ce6:
        if row["cat_id"] == "A04":
            row["p297_ref_num"] = "186"
        elif row["cat_id"] == "A09":
            row["p297_ref_num"] = "33"
    expect_fail("CE-6 mutant_a ref_num swap", ce6)

    # CE-7 (F08 mutant_b): Swap primary_task between A04 and A09 within Implicit Representation
    ce7 = copy.deepcopy(ct_rows)
    r_a04 = [r for r in ce7 if r["cat_id"] == "A04"][0]
    r_a09 = [r for r in ce7 if r["cat_id"] == "A09"][0]
    r_a04["primary_task"], r_a09["primary_task"] = r_a09["primary_task"], r_a04["primary_task"]
    expect_fail("CE-7 mutant_b primary_task swap", ce7)

    # CE-8 (F08 mutant_c): Keep p297_* and swap all local corpus fields between A04 and A35
    ce8 = copy.deepcopy(ct_rows)
    r_a04 = [r for r in ce8 if r["cat_id"] == "A04"][0]
    r_a35 = [r for r in ce8 if r["cat_id"] == "A35"][0]
    local_cols = [
        "cat_id", "paper_id", "bib_key", "corpus_year", "corpus_venue",
        "evidence_level", "physical_tier", "core_protocol_id", "primary_task",
        "composable_regimes", "quant_real_robot", "c1_online_real_loop",
        "c2_online_spatial_audio", "c3_autonomous_stop_status", "c4_quant_real_sr",
        "stop_type", "strict_4_confirmed", "strict_learned_confirmed",
        "discrepancy_flag", "discrepancy_note",
    ]
    for col in local_cols:
        r_a04[col], r_a35[col] = r_a35[col], r_a04[col]
    expect_fail("CE-8 mutant_c local-field swap", ce8)

    # CE-9: C-condition contradiction (setting T5 row c3=Confirmed with c1=False)
    ce9 = copy.deepcopy(ct_rows)
    ce9[0]["c3_autonomous_stop_status"] = "Confirmed"
    ce9[0]["stop_type"] = "Learned"
    expect_fail("CE-9 C-condition contradiction", ce9)


def main() -> int:
    parser = argparse.ArgumentParser(description="Reproduce 12-study cross-taxonomy verification.")
    parser.add_argument(
        "--run-counterexamples",
        action="store_true",
        help="Run negative counterexample and permutation invariance tests after positive checks.",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    ct_path = repo_root / "04_tables_and_matrices" / "cross_taxonomy_12_studies.csv"
    pm_path = repo_root / "02_catalogs_and_code" / "papers_master_index.csv"
    cmap_path = repo_root / "01_bibliography" / "citation_mapping_table_308.csv"
    core_path = repo_root / "03_evidence_base" / "core_52_protocols_evidence.csv"

    assert ct_path.is_file(), f"Missing {ct_path}"
    assert core_path.is_file(), f"Missing {core_path}"
    assert not ct_path.read_bytes().startswith(b"\xef\xbb\xbf"), (
        "cross_taxonomy_12_studies.csv must be UTF-8 without BOM"
    )

    with ct_path.open("r", encoding="utf-8", newline="") as f:
        ct_rows = list(csv.DictReader(f))
    with pm_path.open("r", encoding="utf-8-sig", newline="") as f:
        pm_rows = list(csv.DictReader(f))
    with cmap_path.open("r", encoding="utf-8-sig", newline="") as f:
        cmap_rows = list(csv.DictReader(f))
    with core_path.open("r", encoding="utf-8", newline="") as f:
        core_rows = list(csv.DictReader(f))

    pm_by_cat = {r["cat_id"]: r for r in pm_rows}
    cmap_by_pid = {r["CorpusID"]: r for r in cmap_rows}
    core_by_proto = {r["protocol_id"]: r for r in core_rows}

    # Verify P297 itself is cited in both Main and SM
    p297_pm = pm_by_cat["F18"]
    p297_cm = cmap_by_pid["P297"]
    assert p297_pm["bib_key"] == "ieong2025arxiv-multimodal"
    assert p297_pm["cite_scope"] == "R2+SM", f"Expected P297 cite_scope R2+SM, got {p297_pm['cite_scope']}"
    assert p297_cm["CitedIn_Main"] == "Yes" and p297_cm["CitedIn_SM"] == "Yes"

    res = evaluate_cross_taxonomy(ct_rows, pm_by_cat, cmap_by_pid, core_by_proto)

    # Dynamic scope and year-window computations from papers_master_index.csv (never positional slicing)
    block_i_rows = [r for r in pm_rows if r["category_code"] == "A"]
    block_i_total = len(block_i_rows)
    matched_count = len(res["joined"])  # type: ignore[arg-type]
    remaining_block_i = block_i_total - matched_count

    b1_2025 = sum(1 for r in block_i_rows if int(r["year"]) == 2025)
    b1_2026star = sum(1 for r in block_i_rows if int(r["year"]) >= 2026)
    all_2025 = sum(1 for r in pm_rows if int(r["year"]) == 2025)
    all_2026star = sum(1 for r in pm_rows if int(r["year"]) >= 2026)

    assert len(pm_rows) == 303
    assert block_i_total == 52 and remaining_block_i == 40
    assert (b1_2025, b1_2026star, b1_2025 + b1_2026star) == (7, 23, 30)
    assert (all_2025, all_2026star, all_2025 + all_2026star) == (33, 57, 90)

    print("[OK] Cross-taxonomy 12-study reproducibility verification passed:")
    print(f"  - P297 (F18, ieong2025arxiv-multimodal): cite_scope={p297_pm['cite_scope']}, CitedIn_Main={p297_cm['CitedIn_Main']}, CitedIn_SM={p297_cm['CitedIn_SM']}")
    print(f"  - External Table 6 domain partition: {res['domain_counts']} (sum=12)")
    print(f"  - Implicit Representation (N=7) across Fig. 5 tasks (5 classes): {res['implicit_tasks']}")
    print(f"  - Physical execution tiers (N=12): {res['tier_counts']}")
    print(
        f"  - Quantitative hardware: {len(res['quant_real_cats'])}/12 ({', '.join(res['quant_real_cats'])})"
        f" -> strict 4-criteria confirmed: {len(res['strict4_cats'])}/12 ({', '.join(res['strict4_cats'])}, Rule-based)"
        f" -> confirmed learned Stop: {len(res['learned_cats'])}/12"
    )
    print(f"  - Primary-source Table 6 discrepancy rows ({len(res['disc_refs'])}): refs {res['disc_refs']}")
    print(
        f"  - Scope boundary: Block I total={block_i_total}, Table 6 representative sample={matched_count}, "
        f"remaining Block I={remaining_block_i} (descriptive sample comparison, NOT omissions and NOT a 12/52 full-survey overlap rate)."
    )
    print(
        "  - Full-bibliography match boundary: 14 Block I matches across P297's full 199-entry bibliography "
        "additionally include platform refs [7] (A02 SoundSpaces) and [64] (A05 SoundSpaces 2.0), which are NOT Table 6 methods."
    )
    print(
        f"  - Cutoff window (2025/2026*): Block I = {b1_2025}+{b1_2026star}={b1_2025 + b1_2026star}; "
        f"Full 303 corpus = {all_2025}+{all_2026star}={all_2025 + all_2026star}."
    )

    if args.run_counterexamples:
        run_counterexamples(ct_rows, pm_by_cat, cmap_by_pid, core_by_proto)
        print("[OK] All 9 negative counterexamples and 1 positive permutation check passed.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
