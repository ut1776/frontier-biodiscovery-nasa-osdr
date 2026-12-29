# Precision Health — OSD-316 Evidence Package

This directory contains a compact evidence snapshot for the Precision Health track, limited to values traceable to the committed Notebook 05 source-level pilot report and the subsequently reported aggregate crosswalk audit.

## Contents

- `tables/osd316_pilot_assignment_summary.csv` — V, D, J, and complete V/D/J assignment counts and rates.
- `tables/osd316_productivity_classification_audit.csv` — parsed productivity-field counts and interpretation safeguards.
- `tables/osd316_crosswalk_validation_summary.csv` — aggregate 33/33 validation counts only; not a row-level sample crosswalk.
- `figures/fig01_osd316_igh_assignment_rates.svg` — scalable assignment-rate figure.
- `figures/fig02_osd316_productivity_parse.svg` — scalable productivity-field audit figure.
- `FIGURE_CAPTIONS.md` — publication-style captions and caveats.

## Provenance

The OSD-316 pilot is documented in [Notebook 05](../../notebooks/Precision%20Health/05-precision-health-integrated-findings-mission.ipynb). The notebook records 33 sequencing runs, 2,000 deterministically sampled reads per run (66,000 total), IgBLAST 1.22.0, and OGRDB human IGH reference release 10 (240 sequences: 202 V, 31 D, 7 J). The assignment and productivity counts in the CSV tables reproduce the aggregate values reported by the notebook's final source-validation cell.

The subsequent accession-based ENA-to-OSDR audit is documented in the research-status record. It reported 33/33 run-to-sample matches, 33/33 participant agreements, and 33/33 group agreements. The original row-level crosswalk CSV was not available in the repository working context during this update. Consequently, only aggregate validation counts are included; no participant IDs, timepoints, or per-run mapping rows have been synthesized.

## Interpretation limits

- This is a deterministic 2,000-read-per-run pilot, not a full-depth analysis.
- Assignment rates do not measure productive B-cell frequency.
- The large UNCLASSIFIED productivity category is an unresolved technical issue, not a biological result.
- V/D/J gene-usage diversity is not equivalent to clonotype diversity.
- Participant-level trajectories are not reproduced in this evidence package.
- The 33/33 crosswalk status is reported aggregate working-analysis evidence; the row-level artifact and its source metadata are still required for independent repository-level reproduction.
- No causal, clinical, or population-level conclusion is supported.

Raw FASTQ files and private proposal PDFs are intentionally excluded.
