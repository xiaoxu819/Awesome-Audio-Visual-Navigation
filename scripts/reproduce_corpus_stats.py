#!/usr/bin/env python3
"""
Reproducibility verification script for the 297-study Embodied Audio-Visual Navigation (AVN) corpus.

Verifies:
1. Locked corpus closure: 297 = 46 (Block I) + 103 (Block II) + 130 (Block III) + 18 (Block IV)
2. Five-tier physical execution stratification: 35 (T1) + 5 (T2) + 15 (T3) + 54 (T4) + 188 (T5) = 297
   including key audit anchors (A19 BeDAViN = T5, A40 OmniEcho = T3, A05 SoundSpaces 2.0 = T4, Block I T1 = 4)
3. Orthogonal evidence-level grading (E1/E2/E3a/E3b): zero empty values, A02 = E1, A41 = E3b, A27 = E3b
4. 1-to-1 BibTeX alignment (297 entries: 226 @inproceedings, 40 @article, 31 @misc),
   zero non-ASCII in BibTeX fields, zero same-link doi+url redundancies
5. Zero third-party PDFs or legacy PDF directories in the archive
6. Companion research resource catalog closure (G01-G62 / R1-R62 = 62 entries)
"""

from __future__ import annotations

import collections
import csv
import json
import re
import sys
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent

    csv_path = repo_root / "02_catalogs_and_code" / "papers_master_index.csv"
    json_path = repo_root / "02_catalogs_and_code" / "papers_master_index.json"
    bib_path = repo_root / "01_bibliography" / "avnav_references_normalized.bib"
    g_csv_path = repo_root / "02_catalogs_and_code" / "datasets_simulators_code_G01_G62.csv"

    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    assert len(rows) == 297, f"Expected 297 rows in CSV, got {len(rows)}"

    # Check zero legacy PDF hosting columns or paths
    assert "local_pdf_path" not in rows[0] and "pdf_size_mb" not in rows[0], "Legacy PDF columns still present in CSV"
    pdf_files = [p for p in repo_root.rglob("*.pdf") if ".git" not in p.parts]
    assert not pdf_files, f"Found unexpected PDF files in repository: {pdf_files}"
    assert not (repo_root / "05_papers_corpus_pdf").exists(), "05_papers_corpus_pdf directory still exists"

    # 1. Category and Block counts
    cat_counts = collections.Counter(r["category_code"] for r in rows)
    expected_cats = {"A": 46, "B": 40, "C": 63, "D": 83, "E": 47, "F": 18}
    assert dict(cat_counts) == expected_cats, f"Category mismatch: {dict(cat_counts)}"

    block_i = cat_counts["A"]
    block_ii = cat_counts["B"] + cat_counts["C"]
    block_iii = cat_counts["D"] + cat_counts["E"]
    block_iv = cat_counts["F"]
    assert (block_i, block_ii, block_iii, block_iv) == (46, 103, 130, 18)
    assert block_i + block_ii + block_iii + block_iv == 297

    # 2. Five-tier physical execution stratification
    tier_counts = collections.Counter(r["physical_tier"] for r in rows)
    expected_tiers = {"T1": 35, "T2": 5, "T3": 15, "T4": 54, "T5": 188}
    assert dict(tier_counts) == expected_tiers, f"Tier mismatch: {dict(tier_counts)}"
    assert sum(tier_counts.values()) == 297

    by_cat_id = {r["cat_id"]: r for r in rows}
    assert by_cat_id["A19"]["physical_tier"] == "T5", "A19 (BeDAViN) must be T5"
    assert by_cat_id["A40"]["physical_tier"] == "T3", "A40 (OmniEcho) must be T3"
    assert by_cat_id["A05"]["physical_tier"] == "T4", "A05 (SoundSpaces 2.0) must be T4"
    block_i_t1 = [r["cat_id"] for r in rows if r["category_code"] == "A" and r["physical_tier"] == "T1"]
    assert block_i_t1 == ["A32", "A33", "A36", "A37"], f"Unexpected Block I T1: {block_i_t1}"

    # 3. Evidence level & publication status checks
    empty_ev = [r["cat_id"] for r in rows if not r["evidence_level"].strip()]
    assert not empty_ev, f"Empty evidence_level found: {empty_ev}"
    ev_counts = collections.Counter(r["evidence_level"] for r in rows)
    expected_evs = {"E1": 154, "E2": 106, "E3a": 31, "E3b": 6}
    assert dict(ev_counts) == expected_evs, f"Evidence level mismatch: {dict(ev_counts)}"
    assert by_cat_id["A02"]["evidence_level"] == "E1", "A02 must be E1"
    assert by_cat_id["A41"]["evidence_level"] == "E3b", "A41 must be E3b"
    assert by_cat_id["A27"]["evidence_level"] == "E3b", "A27 must be E3b"

    status_counts = collections.Counter(r["pub_status"] for r in rows)
    assert dict(status_counts) == {"published": 260, "preprint": 31, "accepted (forth.)": 6}

    # 4. JSON consistency
    with json_path.open("r", encoding="utf-8") as f:
        j_data = json.load(f)
    assert j_data["total_papers"] == 297
    assert len(j_data["papers"]) == 297
    for p in j_data["papers"]:
        r = by_cat_id[p["cat_id"]]
        assert p["bib_key"] == r["bib_key"]
        assert p["evidence_level"] == r["evidence_level"]
        assert p["physical_tier"] == r["physical_tier"]
        assert "local_pdf_path" not in p and "pdf_size_mb" not in p

    # 5. BibTeX consistency
    bib_txt = bib_path.read_text(encoding="utf-8")
    non_ascii_fields = [
        (idx, line)
        for idx, line in enumerate(bib_txt.splitlines(), 1)
        if not line.startswith("%") and any(ord(ch) > 127 for ch in line)
    ]
    assert not non_ascii_fields, f"Non-ASCII in BibTeX fields: {non_ascii_fields}"

    entries = re.findall(r"@(\w+)\{([^,]+),([\s\S]*?)\n\}", bib_txt)
    assert len(entries) == 297, f"Expected 297 BibTeX entries, got {len(entries)}"
    entry_types = collections.Counter(t.lower() for t, _, _ in entries)
    assert dict(entry_types) == {"inproceedings": 226, "article": 40, "misc": 31}, dict(entry_types)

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

    # 6. G01-G62 catalog check
    with g_csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        g_rows = list(csv.DictReader(f))
    assert len(g_rows) == 62, f"Expected 62 G-resources, got {len(g_rows)}"

    print("[OK] Embodied AVN 297-study corpus reproducibility checks passed:")
    print(f"  - Total papers: {len(rows)} = {block_i} (Block I) + {block_ii} (Block II) + {block_iii} (Block III) + {block_iv} (Block IV)")
    print(f"  - Categories: A={cat_counts['A']}, B={cat_counts['B']}, C={cat_counts['C']}, D={cat_counts['D']}, E={cat_counts['E']}, F={cat_counts['F']}")
    print(f"  - Five-tier physical execution: {tier_counts['T1']} (T1) + {tier_counts['T2']} (T2) + {tier_counts['T3']} (T3) + {tier_counts['T4']} (T4) + {tier_counts['T5']} (T5) = {sum(tier_counts.values())}")
    print(f"  - Evidence levels: E1={ev_counts['E1']}, E2={ev_counts['E2']}, E3a={ev_counts['E3a']}, E3b={ev_counts['E3b']} (0 empty)")
    print(f"  - Publication status: published={status_counts['published']}, preprint={status_counts['preprint']}, accepted_forth={status_counts['accepted (forth.)']}")
    print(f"  - BibTeX entries: {len(entries)} ({dict(entry_types)}), 0 non-ASCII, 0 doi+url redundancies")
    print(f"  - Research resource entries (G01-G62 / R1-R62): {len(g_rows)}")
    print("  - Third-party PDFs in archive: 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
