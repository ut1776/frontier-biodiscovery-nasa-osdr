#!/usr/bin/env python3
"""Structural CI checks for Frontier BioDiscovery research artifacts.

This validates repository organization and artifact availability. It does not
execute notebooks or establish scientific validity or competition submission.
"""
from __future__ import annotations

import html
import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_STRUCTURE = [
    ".github/workflows/validate-research-artifacts.yml",
    "README.md",
    "CITATION.cff",
    "requirements.txt",
    "docs/quickstart.md",
    "docs/research_strategy.md",
    "docs/final_readiness.md",
    "space_crops/README.md",
    "precision_health/README.md",
    "submission/README.md",
    "notebooks",
    "assets",
    "outputs/figures",
    "outputs/precision_health/figures",
]
EXPECTED_FIGURES = [
    "assets/space-crops-growth.svg",
    "assets/precision-health-repertoire.svg",
    "outputs/figures/rna_seq_experimental_design.png",
    "outputs/figures/rna_seq_sample_pca.png",
    "outputs/figures/differential_expression_by_genotype_light.png",
    "outputs/figures/directional_go_enrichment_heatmap.png",
    "outputs/figures/recurrent_biological_processes.png",
    "outputs/figures/representative_gene_expression_changes.png",
    "outputs/precision_health/figures/fig01_osd316_igh_assignment_rates.svg",
    "outputs/precision_health/figures/fig02_osd316_productivity_parse.svg",
]
MARKDOWN_IMAGE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")
HTML_IMAGE = re.compile(r"""<img\b[^>]*?\bsrc=["']([^"']+)["']""", re.IGNORECASE)


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)


def check_remote_image(url: str) -> None:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "FrontierBioDiscovery-CI/1.0", "Range": "bytes=0-0"},
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            content_type = response.headers.get("Content-Type", "").lower()
            if response.status not in (200, 206):
                fail(f"remote image returned HTTP {response.status}: {url}")
            if not (content_type.startswith("image/") or "octet-stream" in content_type):
                fail(f"remote image has unexpected Content-Type {content_type!r}: {url}")
    except (urllib.error.URLError, TimeoutError) as exc:
        fail(f"remote image could not be reached: {url} ({exc})")
    print(f"  OK remote image: {url}")


def main() -> None:
    print("== Repository structure ==")
    for relative in EXPECTED_STRUCTURE:
        path = ROOT / relative
        if not path.exists():
            fail(f"required repository path missing: {relative}")
        print(f"  OK {relative}")

    print("\n== Figure assets ==")
    for relative in EXPECTED_FIGURES:
        path = ROOT / relative
        if not path.is_file() or path.stat().st_size == 0:
            fail(f"required figure asset missing or empty: {relative}")
        if path.suffix.lower() == ".svg":
            try:
                ET.parse(path)
            except ET.ParseError as exc:
                fail(f"invalid SVG/XML {relative}: {exc}")
        print(f"  OK {relative} ({path.stat().st_size:,} bytes)")

    print("\n== Jupyter notebooks ==")
    notebooks = sorted((ROOT / "notebooks").rglob("*.ipynb"))
    if not notebooks:
        fail("no Jupyter notebooks found under notebooks/")
    for path in notebooks:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            fail(f"invalid notebook JSON {path.relative_to(ROOT)}: {exc}")
        if not isinstance(data.get("cells"), list) or "nbformat" not in data:
            fail(f"invalid notebook structure: {path.relative_to(ROOT)}")
        print(f"  OK {path.relative_to(ROOT)}")

    print("\n== CSV artifacts ==")
    import csv
    csv_files = sorted((ROOT / "outputs").rglob("*.csv"))
    for path in csv_files:
        try:
            with path.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.reader(handle, strict=True))
        except (OSError, UnicodeError, csv.Error) as exc:
            fail(f"invalid CSV {path.relative_to(ROOT)}: {exc}")
        if not rows or not rows[0]:
            fail(f"empty CSV or header: {path.relative_to(ROOT)}")
        width = len(rows[0])
        if any(len(row) != width for row in rows[1:]):
            fail(f"inconsistent CSV column counts: {path.relative_to(ROOT)}")
        print(f"  OK {path.relative_to(ROOT)} ({len(rows)-1:,} data rows)")
    print(f"  Total CSV files: {len(csv_files)}")

    print("\n== README image links ==")
    readmes = sorted(set(ROOT.rglob("README.md")) | {ROOT / "README.md"})
    total_images = 0
    for readme in readmes:
        if not readme.is_file():
            continue
        source = readme.read_text(encoding="utf-8")
        targets = MARKDOWN_IMAGE.findall(source) + HTML_IMAGE.findall(source)
        for raw_target in targets:
            target = html.unescape(raw_target.strip()).strip("<>")
            parsed = urlparse(target)
            if parsed.scheme in ("http", "https"):
                check_remote_image(target)
            elif parsed.scheme == "data":
                continue
            elif parsed.scheme:
                fail(f"unsupported README image URL scheme in {readme.relative_to(ROOT)}: {target}")
            else:
                local_target = unquote(target.split("#", 1)[0].split("?", 1)[0])
                resolved = (readme.parent / local_target).resolve()
                if not resolved.is_file():
                    fail(f"broken local README image in {readme.relative_to(ROOT)}: {target}")
                print(f"  OK local image: {readme.relative_to(ROOT)} -> {target}")
            total_images += 1
    if total_images == 0:
        fail("no README image references were discovered")
    print(f"  Total README image references checked: {total_images}")

    print("\n== Proposal PDF audit ==")
    proposal_pdfs = sorted((ROOT / "submission").rglob("*.pdf"))
    if not proposal_pdfs:
        print("  INFO: no proposal PDFs are committed; submission/README.md states PDFs remain in private working storage.")
        print("  INFO: private proposal files cannot be inspected by this public-repository CI.")
    else:
        for path in proposal_pdfs:
            if path.stat().st_size < 8:
                fail(f"proposal PDF is empty or too small: {path.relative_to(ROOT)}")
            with path.open("rb") as handle:
                signature = handle.read(5)
            if signature != b"%PDF-":
                fail(f"proposal file does not have a PDF signature: {path.relative_to(ROOT)}")
            print(f"  OK PDF signature: {path.relative_to(ROOT)} ({path.stat().st_size:,} bytes)")
        print(f"  Proposal PDFs checked: {len(proposal_pdfs)}")

    print("\nPASS: repository structure, figure assets, notebooks, CSVs, README images, and proposal-file audit completed.")
    print("SCOPE: structural validation only; no notebook execution, scientific validation, or competition-upload verification.")


if __name__ == "__main__":
    main()
