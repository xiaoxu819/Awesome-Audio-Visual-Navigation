#!/usr/bin/env python3
"""
Reproducibility verification script for the 303-study Embodied Audio-Visual Navigation (AVN) corpus
(Baseline 297 + F01 bounded supplemental screening +6 = 303).

Verifies:
1. Corpus closure: 303 = 52 (Block I) + 103 (Block II) + 130 (Block III) + 18 (Block IV)
2. Five-tier physical execution stratification: 35 (T1) + 6 (T2) + 16 (T3) + 54 (T4) + 192 (T5) = 303
   (T1+T2 = 41 [13.5%]; T4+T5 = 246 [81.2%])
3. Dual-implementation exact two-sided Fisher exact p-values (math.comb float vs Fraction exact rational, Block I vs Blocks III+IV):
   all T1+T2 (6/52 vs. 22/148): p = 0.647441 (0.647)
   all T1 only (6/52 vs. 20/148): p = 0.814301 (0.814)
   published-only E1+E2 T1+T2 (6/41 vs. 17/131): p = 0.794983 (0.795)
   excluding E3a only (keep E3b, N=270, 6/43 vs. 18/133): p = 1.000000 (1.000)
4. Orthogonal evidence-level grading (E1=159, E2=105, E3a=33, E3b=6; zero empty values)
   and publication status (published=264, preprint=33, accepted (forth.)=6)
5. 1-to-1 BibTeX alignment (303 corpus entries: 229 @inproceedings, 41 @article, 33 @misc;
   308 master entries = 303 corpus + 5 foundational; Main=192, SM=96, overlap=80, union=208),
   zero non-ASCII in BibTeX fields, zero same-link doi+url redundancies
6. Cross-file parity across papers_master_index.csv/json, citation_mapping_table_308.csv,
   corpus_303_manifest.csv, and core_52_protocols_evidence.csv (key-joined, zero positional slicing)
7. Zero third-party PDFs or legacy PDF directories in the archive
8. Companion research resource catalog closure (G01-G62 / R1-R62 = 62 entries)
"""

from __future__ import annotations

import collections
import csv
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path


def fisher_exact_two_sided_comb(a: int, b: int, c: int, d: int) -> float:
    """Implementation 1: float hypergeometric summation via math.comb."""
    r1 = a + b
    r2 = c + d
    c1 = a + c
    n = r1 + r2
    denom = math.comb(n, c1)

    def hypergeom_prob(x: int) -> float:
        return (math.comb(r1, x) * math.comb(r2, c1 - x)) / denom

    p_obs = hypergeom_prob(a)
    lo = max(0, c1 - r2)
    hi = min(r1, c1)
    p_val = sum(
        hypergeom_prob(x)
        for x in range(lo, hi + 1)
        if hypergeom_prob(x) <= p_obs * (1.0 + 1e-12)
    )
    return min(1.0, p_val)


def fisher_exact_two_sided_exact(a: int, b: int, c: int, d: int) -> Fraction:
    """Implementation 2: exact rational hypergeometric summation via factorial & Fraction."""
    r1 = a + b
    r2 = c + d
    c1 = a + c
    n = r1 + r2
    c2 = n - c1
    fact = math.factorial

    def ways(x: int) -> int:
        return (
            (fact(r1) // (fact(x) * fact(r1 - x)))
            * (fact(r2) // (fact(c1 - x) * fact(r2 - (c1 - x))))
        )

    denom = fact(n) // (fact(c1) * fact(c2))
    obs_ways = ways(a)
    lo = max(0, c1 - r2)
    hi = min(r1, c1)
    num = sum(ways(x) for x in range(lo, hi + 1) if ways(x) <= obs_ways)
    return Fraction(num, denom)


def dual_fisher_two_sided(a: int, b: int, c: int, d: int) -> tuple[float, Fraction]:
    p_float = fisher_exact_two_sided_comb(a, b, c, d)
    p_frac = fisher_exact_two_sided_exact(a, b, c, d)
    assert abs(p_float - float(p_frac)) < 1e-12, (
        f"Dual Fisher mismatch: comb={p_float} vs exact={float(p_frac)}"
    )
    return p_float, p_frac


def block_of(category_code: str) -> str:
    if category_code == "A":
        return "I"
    if category_code in ("B", "C"):
        return "II"
    if category_code in ("D", "E"):
        return "III"
    if category_code == "F":
        return "IV"
    raise ValueError(f"Unknown category_code: {category_code}")


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent

    csv_path = repo_root / "02_catalogs_and_code" / "papers_master_index.csv"
    json_path = repo_root / "02_catalogs_and_code" / "papers_master_index.json"
    bib_path = repo_root / "01_bibliography" / "avnav_references_normalized.bib"
    master_bib_path = repo_root / "01_bibliography" / "master_references_308.bib"
    main_bib_path = repo_root / "01_bibliography" / "main_manuscript_192.bib"
    supp_bib_path = repo_root / "01_bibliography" / "supplementary_material_96.bib"
    mapping_csv_path = repo_root / "01_bibliography" / "citation_mapping_table_308.csv"
    manifest_csv_path = (
        repo_root / "03_evidence_base" / "screening_and_alignment" / "corpus_303_manifest.csv"
    )
    g_csv_path = repo_root / "02_catalogs_and_code" / "datasets_simulators_code_G01_G62.csv"
    core52_csv_path = repo_root / "03_evidence_base" / "core_52_protocols_evidence.csv"

    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    assert len(rows) == 303, f"Expected 303 rows in CSV, got {len(rows)}"

    # Check zero legacy PDF hosting columns or paths
    assert "local_pdf_path" not in rows[0] and "pdf_size_mb" not in rows[0], "Legacy PDF columns still present in CSV"
    pdf_files = [p for p in repo_root.rglob("*.pdf") if ".git" not in p.parts]
    assert not pdf_files, f"Found unexpected PDF files in repository: {pdf_files}"
    assert not (repo_root / "05_papers_corpus_pdf").exists(), "05_papers_corpus_pdf directory still exists"

    # 1. Category and Block counts (keyed by category_code, never positional slicing)
    cat_counts = collections.Counter(r["category_code"] for r in rows)
    expected_cats = {"A": 52, "B": 40, "C": 63, "D": 83, "E": 47, "F": 18}
    assert dict(cat_counts) == expected_cats, f"Category mismatch: {dict(cat_counts)}"

    block_i = cat_counts["A"]
    block_ii = cat_counts["B"] + cat_counts["C"]
    block_iii = cat_counts["D"] + cat_counts["E"]
    block_iv = cat_counts["F"]
    assert (block_i, block_ii, block_iii, block_iv) == (52, 103, 130, 18)
    assert block_i + block_ii + block_iii + block_iv == 303

    # 2. Five-tier physical execution stratification (overall and per-block)
    tier_counts = collections.Counter(r["physical_tier"] for r in rows)
    expected_tiers = {"T1": 35, "T2": 6, "T3": 16, "T4": 54, "T5": 192}
    assert dict(tier_counts) == expected_tiers, f"Tier mismatch: {dict(tier_counts)}"
    assert sum(tier_counts.values()) == 303
    assert tier_counts["T1"] + tier_counts["T2"] == 41
    assert tier_counts["T4"] + tier_counts["T5"] == 246

    expected_block_tiers = {
        "I": {"T1": 6, "T2": 0, "T3": 1, "T4": 1, "T5": 44},
        "II": {"T1": 9, "T2": 4, "T3": 6, "T4": 52, "T5": 32},
        "III": {"T1": 19, "T2": 2, "T3": 9, "T4": 0, "T5": 100},
        "IV": {"T1": 1, "T2": 0, "T3": 0, "T4": 1, "T5": 16},
    }
    for blk_name, exp_map in expected_block_tiers.items():
        sub = [r for r in rows if block_of(r["category_code"]) == blk_name]
        got_map = {t: sum(1 for r in sub if r["physical_tier"] == t) for t in ("T1", "T2", "T3", "T4", "T5")}
        assert got_map == exp_map, f"Block {blk_name} tier mismatch: {got_map} != {exp_map}"

    by_cat_id = {r["cat_id"]: r for r in rows}
    by_pid = {r["paper_id"]: r for r in rows}
    assert len(by_cat_id) == 303 and len(by_pid) == 303

    assert by_cat_id["A19"]["physical_tier"] == "T5", "A19 (BeDAViN) must be T5"
    assert by_cat_id["A40"]["physical_tier"] == "T3", "A40 (OmniEcho) must be T3"
    assert by_cat_id["A05"]["physical_tier"] == "T4", "A05 (SoundSpaces 2.0) must be T4"
    assert by_cat_id["E33"]["physical_tier"] == "T2", "E33 (SEEK, P265) must be T2"
    assert by_cat_id["E01"]["physical_tier"] == "T3", "E01 (SCITOS, P233) must be T3"
    assert by_cat_id["E19"]["bib_key"] == "krantz2022arxiv-instancespecific", "E19 (P251) must be krantz2022arxiv-instancespecific"
    assert by_cat_id["E19"]["year"] == "2022" and by_cat_id["E19"]["entry_type"] == "misc"
    assert by_cat_id["E19"]["pub_status"] == "preprint" and by_cat_id["E19"]["evidence_level"] == "E3a"

    # Key-sorted Block I T1 check (must not depend on paper_id == cat_id order)
    block_i_t1 = sorted(
        [r["cat_id"] for r in rows if r["category_code"] == "A" and r["physical_tier"] == "T1"],
        key=lambda cid: int(cid[1:]),
    )
    assert block_i_t1 == ["A32", "A33", "A36", "A37", "A47", "A50"], f"Unexpected Block I T1: {block_i_t1}"

    # 3. Evidence level & publication status checks
    empty_ev = [r["cat_id"] for r in rows if not r["evidence_level"].strip()]
    assert not empty_ev, f"Empty evidence_level found: {empty_ev}"
    ev_counts = collections.Counter(r["evidence_level"] for r in rows)
    expected_evs = {"E1": 159, "E2": 105, "E3a": 33, "E3b": 6}
    assert dict(ev_counts) == expected_evs, f"Evidence level mismatch: {dict(ev_counts)}"
    assert by_cat_id["A02"]["evidence_level"] == "E1"
    assert by_cat_id["A41"]["evidence_level"] == "E3b"
    assert by_cat_id["A27"]["evidence_level"] == "E3b"

    status_counts = collections.Counter(r["pub_status"] for r in rows)
    assert dict(status_counts) == {"published": 264, "preprint": 33, "accepted (forth.)": 6}, dict(status_counts)

    # Published-only subset (264 = E1 + E2)
    pub_rows = [r for r in rows if r["evidence_level"] in ("E1", "E2")]
    assert len(pub_rows) == 264
    pub_tiers = collections.Counter(r["physical_tier"] for r in pub_rows)
    assert dict(pub_tiers) == {"T1": 31, "T2": 5, "T3": 11, "T4": 48, "T5": 169}, dict(pub_tiers)
    pub_blocks = collections.Counter(block_of(r["category_code"]) for r in pub_rows)
    assert dict(pub_blocks) == {"I": 41, "II": 92, "III": 117, "IV": 14}, dict(pub_blocks)

    # 4. Dual-implementation exact two-sided Fisher exact tests (Block I vs. Blocks III+IV)
    b1_all = [r for r in rows if block_of(r["category_code"]) == "I"]
    b34_all = [r for r in rows if block_of(r["category_code"]) in ("III", "IV")]
    a_t12 = sum(1 for r in b1_all if r["physical_tier"] in ("T1", "T2"))
    c_t12 = sum(1 for r in b34_all if r["physical_tier"] in ("T1", "T2"))
    assert (a_t12, len(b1_all), c_t12, len(b34_all)) == (6, 52, 22, 148)
    p_all_t12, pf_all_t12 = dual_fisher_two_sided(a_t12, len(b1_all) - a_t12, c_t12, len(b34_all) - c_t12)
    assert abs(p_all_t12 - 0.647441) < 1e-5, f"Unexpected p_all_t12: {p_all_t12}"

    a_t1 = sum(1 for r in b1_all if r["physical_tier"] == "T1")
    c_t1 = sum(1 for r in b34_all if r["physical_tier"] == "T1")
    assert (a_t1, len(b1_all), c_t1, len(b34_all)) == (6, 52, 20, 148)
    p_all_t1, pf_all_t1 = dual_fisher_two_sided(a_t1, len(b1_all) - a_t1, c_t1, len(b34_all) - c_t1)
    assert abs(p_all_t1 - 0.814301) < 1e-5, f"Unexpected p_all_t1: {p_all_t1}"

    b1_pub = [r for r in pub_rows if block_of(r["category_code"]) == "I"]
    b34_pub = [r for r in pub_rows if block_of(r["category_code"]) in ("III", "IV")]
    a_pub = sum(1 for r in b1_pub if r["physical_tier"] in ("T1", "T2"))
    c_pub = sum(1 for r in b34_pub if r["physical_tier"] in ("T1", "T2"))
    assert (a_pub, len(b1_pub), c_pub, len(b34_pub)) == (6, 41, 17, 131)
    p_pub_t12, pf_pub_t12 = dual_fisher_two_sided(a_pub, len(b1_pub) - a_pub, c_pub, len(b34_pub) - c_pub)
    assert abs(p_pub_t12 - 0.794983) < 1e-5, f"Unexpected p_pub_t12: {p_pub_t12}"

    no_e3a_rows = [r for r in rows if r["evidence_level"] != "E3a"]
    assert len(no_e3a_rows) == 270
    b1_no3a = [r for r in no_e3a_rows if block_of(r["category_code"]) == "I"]
    b34_no3a = [r for r in no_e3a_rows if block_of(r["category_code"]) in ("III", "IV")]
    a_no3a = sum(1 for r in b1_no3a if r["physical_tier"] in ("T1", "T2"))
    c_no3a = sum(1 for r in b34_no3a if r["physical_tier"] in ("T1", "T2"))
    assert (a_no3a, len(b1_no3a), c_no3a, len(b34_no3a)) == (6, 43, 18, 133)
    p_no3a_t12, pf_no3a_t12 = dual_fisher_two_sided(a_no3a, len(b1_no3a) - a_no3a, c_no3a, len(b34_no3a) - c_no3a)
    assert abs(p_no3a_t12 - 1.000000) < 1e-6, f"Unexpected p_no3a_t12: {p_no3a_t12}"

    # 5. JSON consistency
    with json_path.open("r", encoding="utf-8") as f:
        j_data = json.load(f)
    assert j_data["total_papers"] == 303
    assert len(j_data["papers"]) == 303
    assert j_data["physical_tier_distribution"] == expected_tiers
    assert j_data["evidence_level_distribution"] == expected_evs
    assert j_data["pub_status_distribution"] == {"accepted (forth.)": 6, "preprint": 33, "published": 264}
    for p in j_data["papers"]:
        r = by_cat_id[p["cat_id"]]
        assert p["paper_id"] == r["paper_id"]
        assert p["bib_key"] == r["bib_key"]
        assert str(p["year"]) == r["year"]
        assert p["entry_type"] == r["entry_type"]
        assert p["pub_status"] == r["pub_status"]
        assert p["evidence_level"] == r["evidence_level"]
        assert p["physical_tier"] == r["physical_tier"]
        assert p["cite_scope"] == r["cite_scope"]
        assert "local_pdf_path" not in p and "pdf_size_mb" not in p

    # 6. Cross-check citation_mapping_table_308.csv, corpus_303_manifest.csv, and core_52_protocols_evidence.csv
    with mapping_csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        map_rows = list(csv.DictReader(f))
    assert len(map_rows) == 308, f"Expected 308 rows in mapping table, got {len(map_rows)}"
    map_corpus = [r for r in map_rows if r["CorpusID"].startswith("P")]
    assert len(map_corpus) == 303
    for mr in map_corpus:
        r = by_cat_id[mr["PartitionCode"]]
        assert mr["CorpusID"] == r["paper_id"], f"Mapping CorpusID mismatch on {mr['PartitionCode']}"
        assert mr["BibKey"] == r["bib_key"], f"Mapping BibKey mismatch on {mr['CorpusID']}"
        assert mr["PubStatus"] == r["pub_status"], f"Mapping PubStatus mismatch on {mr['CorpusID']}"
        assert mr["EvidenceLevel"] == r["evidence_level"], f"Mapping EvidenceLevel mismatch on {mr['CorpusID']}"
        assert mr["PhysTier"] == r["physical_tier"], f"Mapping PhysTier mismatch on {mr['CorpusID']}"

    main_cited = {r["BibKey"] for r in map_rows if r["CitedIn_Main"] == "Yes"}
    sm_cited = {r["BibKey"] for r in map_rows if r["CitedIn_SM"] == "Yes"}
    assert (len(main_cited), len(sm_cited), len(main_cited & sm_cited), len(main_cited | sm_cited)) == (192, 96, 80, 208)

    with manifest_csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        man_rows = list(csv.DictReader(f))
    assert len(man_rows) == 303
    for mr in man_rows:
        r = by_cat_id[mr["新编号"]]
        assert mr["BibKey"] == r["bib_key"], f"Manifest BibKey mismatch on {mr['新编号']}"
        assert mr["出版状态"] == r["pub_status"], f"Manifest pub_status mismatch on {mr['新编号']}"
        assert mr["证据等级"] == r["evidence_level"], f"Manifest evidence_level mismatch on {mr['新编号']}"
        assert mr["物理执行层级"] == r["physical_tier"], f"Manifest physical_tier mismatch on {mr['新编号']}"

    with core52_csv_path.open("r", encoding="utf-8", newline="") as f:
        core_rows = list(csv.DictReader(f))
    assert {r["cat_id"] for r in core_rows} == {r["cat_id"] for r in rows if r["category_code"] == "A"}

    # 7. BibTeX consistency (303 normalized + 308 master + 192 main + 96 sm)
    bib_txt = bib_path.read_text(encoding="utf-8")
    non_ascii_fields = [
        (idx, line)
        for idx, line in enumerate(bib_txt.splitlines(), 1)
        if not line.startswith("%") and any(ord(ch) > 127 for ch in line)
    ]
    assert not non_ascii_fields, f"Non-ASCII in normalized BibTeX fields: {non_ascii_fields}"

    entries = re.findall(r"@(\w+)\{([^,]+),([\s\S]*?)\n\}", bib_txt)
    assert len(entries) == 303, f"Expected 303 BibTeX entries, got {len(entries)}"
    entry_types = collections.Counter(t.lower() for t, _, _ in entries)
    assert dict(entry_types) == {"inproceedings": 229, "article": 41, "misc": 33}, dict(entry_types)

    bib_keys = {k.strip() for _, k, _ in entries}
    csv_keys = {r["bib_key"] for r in rows}
    assert bib_keys == csv_keys, f"BibTeX/CSV key mismatch: {bib_keys ^ csv_keys}"

    dup_doi_url = []
    for _, key, body in entries:
        m_doi = re.search(r"doi\s*=\s*\{([^}]+)\}", body)
        m_url = re.search(r"url\s*=\s*\{([^}]+)\}", body)
        if m_doi and m_url and "doi.org/" in m_url.group(1).lower():
            dup_doi_url.append(key.strip())
    assert not dup_doi_url, f"Redundant doi+doi.org url entries: {dup_doi_url}"

    master_bib_txt = master_bib_path.read_text(encoding="utf-8")
    master_non_ascii = [
        (idx, line)
        for idx, line in enumerate(master_bib_txt.splitlines(), 1)
        if any(ord(ch) > 127 for ch in line)
    ]
    assert not master_non_ascii, f"Non-ASCII in master_references_308.bib: {master_non_ascii}"
    master_entries = re.findall(r"@(\w+)\{([^,]+),([\s\S]*?)\n\}", master_bib_txt)
    assert len(master_entries) == 308, f"Expected 308 master BibTeX entries, got {len(master_entries)}"
    master_keys = {k.strip() for _, k, _ in master_entries}
    map_all_keys = {r["BibKey"] for r in map_rows}
    assert master_keys == map_all_keys, f"Master BibTeX/Mapping key mismatch: {master_keys ^ map_all_keys}"

    main_entries = re.findall(r"@(\w+)\{([^,]+),([\s\S]*?)\n\}", main_bib_path.read_text(encoding="utf-8"))
    supp_entries = re.findall(r"@(\w+)\{([^,]+),([\s\S]*?)\n\}", supp_bib_path.read_text(encoding="utf-8"))
    assert {k.strip() for _, k, _ in main_entries} == main_cited
    assert {k.strip() for _, k, _ in supp_entries} == sm_cited

    # 8. G01-G62 catalog check
    with g_csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        g_rows = list(csv.DictReader(f))
    assert len(g_rows) == 62, f"Expected 62 G-resources, got {len(g_rows)}"

    print("[OK] Embodied AVN 303-study corpus reproducibility checks passed:")
    print(f"  - Total papers: {len(rows)} = {block_i} (Block I: 46 baseline + 6 F01) + {block_ii} (Block II) + {block_iii} (Block III) + {block_iv} (Block IV)")
    print(f"  - Categories: A={cat_counts['A']}, B={cat_counts['B']}, C={cat_counts['C']}, D={cat_counts['D']}, E={cat_counts['E']}, F={cat_counts['F']}")
    print(
        f"  - Five-tier physical execution: {tier_counts['T1']} (T1, {100*tier_counts['T1']/303:.1f}%) "
        f"+ {tier_counts['T2']} (T2, {100*tier_counts['T2']/303:.1f}%) "
        f"+ {tier_counts['T3']} (T3, {100*tier_counts['T3']/303:.1f}%) "
        f"+ {tier_counts['T4']} (T4, {100*tier_counts['T4']/303:.1f}%) "
        f"+ {tier_counts['T5']} (T5, {100*tier_counts['T5']/303:.1f}%) "
        f"= {sum(tier_counts.values())} (T1+T2={tier_counts['T1']+tier_counts['T2']} [{100*(tier_counts['T1']+tier_counts['T2'])/303:.1f}%], "
        f"T4+T5={tier_counts['T4']+tier_counts['T5']} [{100*(tier_counts['T4']+tier_counts['T5'])/303:.1f}%])"
    )
    print(f"  - Evidence levels: E1={ev_counts['E1']}, E2={ev_counts['E2']}, E3a={ev_counts['E3a']}, E3b={ev_counts['E3b']} (0 empty)")
    print(f"  - Publication status: published={status_counts['published']}, preprint={status_counts['preprint']}, accepted_forth={status_counts['accepted (forth.)']}")
    print(
        f"  - Dual-impl two-sided Fisher exact (Block I vs. Blocks III+IV): "
        f"all T1+T2 (6/52 vs 22/148) p={p_all_t12:.6f} ({p_all_t12:.3f}, frac={pf_all_t12}); "
        f"all T1 only (6/52 vs 20/148) p={p_all_t1:.6f} ({p_all_t1:.3f}); "
        f"published E1+E2 T1+T2 (6/41 vs 17/131) p={p_pub_t12:.6f} ({p_pub_t12:.3f}); "
        f"excl. E3a only (6/43 vs 18/133) p={p_no3a_t12:.6f} ({p_no3a_t12:.3f})"
    )
    print(
        f"  - BibTeX entries: {len(entries)} corpus ({dict(entry_types)}) + 5 foundational = {len(master_entries)} master; "
        f"Main={len(main_cited)}, SM={len(sm_cited)}, Overlap={len(main_cited & sm_cited)}, Union={len(main_cited | sm_cited)}, "
        f"0 non-ASCII, 0 doi+url redundancies"
    )
    print(f"  - Research resource entries (G01-G62 / R1-R62): {len(g_rows)}")
    print("  - Third-party PDFs in archive: 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
