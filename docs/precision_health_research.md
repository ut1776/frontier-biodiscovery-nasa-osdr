# Precision Health Research Record

**Project:** Frontier BioDiscovery  
**Competition:** DrivenData — Data to Discovery: Advancing Space Crops & Astronaut Health  
**Track:** Precision Health  
**Research proposal:** *Individual IgM Antibody-Repertoire Dynamics During Long-Duration Spaceflight*  
**Status date:** 28 December 2026

## 1. Research question and contribution

How do individual IgM antibody repertoires change across preflight, in-flight, and postflight sampling, and which repertoire features distinguish shared responses from participant-specific trajectories?

The proposed contribution is a participant-resolved temporal reanalysis of OSD-316, emphasizing:

- persistence of baseline clonotypes across subsequent sampling windows;
- clonotype turnover and the distinction between shared and participant-specific responses;
- baseline-relative postflight repertoire displacement and recovery;
- cautious interpretation of non-detection in finite sequencing libraries.

The original OSD-316 publication already reported spaceflight-associated repertoire changes in a subset of cosmonauts and persistence after landing. The proposal does **not** claim the first discovery of these changes. Its novelty is the narrower analytical framing around individual temporal structure, clonotype persistence/turnover, and baseline-relative postflight recovery. These are proposed analyses, not established biological findings.

## 2. Primary dataset

| Field | Record |
|---|---|
| NASA OSDR study | OSD-316 |
| GeneLab accession | GLDS-316 |
| Sequence archive project | PRJNA627324 |
| DOI | [10.26030/52jr-2e46](https://doi.org/10.26030/52jr-2e46) |
| Study population | 5 cosmonauts; 4 ground controls |
| Sequencing inventory | 33 runs |
| Sampling | Six collection windows spanning preflight, in-flight, and postflight |
| Assay | Targeted IGH / IgM antibody-repertoire sequencing |
| Pilot processing | 2,000 sampled reads per run; 66,000 total |

The study's six sampling windows include a preflight baseline, two in-flight collections, and postflight collections. Exact participant/timepoint assignment must always be taken from the validated source crosswalk, not inferred from run order.

## 3. Source-level pilot processing

The deterministic pilot was processed using:

- IgBLAST 1.22.0;
- OGRDB human immunoglobulin germline reference release 10;
- 240 reference sequences in the local reference set (202 V, 31 D, 7 J).

### Assignment summary

| Measure | Reads assigned | Rate |
|---|---:|---:|
| V assignment | 65,997 | 99.9955% |
| D assignment | 63,750 | 96.5909% |
| J assignment | 65,932 | 99.8970% |
| Complete V/D/J assignment | 63,686 | 96.4939% |

### Productivity-field summary

| Parsed classification | Reads | Fraction |
|---|---:|---:|
| YES | 0 | 0.0000 |
| NO | 5,748 | 0.0871 |
| UNCLASSIFIED | 60,252 | 0.9129 |

The productivity result is a technical warning, not a biological conclusion. The high unclassified fraction requires explicit validation of the IgBLAST output structure and field parsing, sequence orientation, junction/frame interpretation, stop-codon handling, and the productivity definition. V/D/J assignment alone must not be used to infer productive status.

The pilot subsample supports tool execution and assignment-rate checks. It does not establish full-depth repertoire characteristics, clonotype-level persistence, or clinical biomarkers.

## 4. Participant and group crosswalk

A subsequent accession-based ENA-to-OSDR crosswalk audit reported:

- 33/33 sequencing runs matched to OSDR sample records;
- 33/33 participant agreements;
- 33/33 group agreements.

The working analysis generated `osd316_accession_based_sample_crosswalk.csv`, but the row-level artifact was not available in the repository working context during this update. The repository therefore records the three aggregate 33/33 results in [osd316_crosswalk_validation_summary.csv](../outputs/precision_health/tables/osd316_crosswalk_validation_summary.csv) and does not claim independent row-level reproducibility. Participant identifiers, timepoints, and per-run mappings have not been recreated. The original CSV and retrieval/provenance details remain a required follow-up.

## 5. Primary analysis plan

The full-depth analysis will proceed only after the crosswalk and annotation logic are independently rechecked.

1. Retrieve and checksum the permitted source FASTQ files; preserve accession and file provenance.
2. Confirm IgM-specific assay and sequence selection, read orientation, and trimming/quality rules.
3. Re-run version-pinned IgBLAST/OGRDB annotation at full available depth.
4. Resolve productivity classification and retain explicit unassigned/unclassified categories.
5. Define clonotypes using prespecified V/J and junction/CDR3 criteria, with sensitivity analyses for alternative definitions.
6. Quantify baseline clonotype persistence, emergence/turnover, repertoire overlap, and abundance changes.
7. Estimate participant-specific baseline-relative postflight displacement and recovery trajectories.
8. Compare shared versus participant-specific temporal patterns descriptively; do not overfit group-level models to five cosmonauts.
9. Use read-depth normalization/downsampling and sensitivity analyses to assess robustness.
10. Report effect sizes, uncertainty, missingness, and the consequences of unequal follow-up schedules.

## 6. Novelty and mission relevance

The proposal is deliberately not a re-publication of the original OSD-316 result. It asks whether the temporal organization of the repertoire—particularly baseline-clonotype persistence, turnover, and participant-specific recovery—adds a useful layer of interpretation beyond aggregate or subset-level repertoire change.

If supported by full-depth analysis, these features could inform the design of longitudinal immune-monitoring strategies for future long-duration missions. They are candidate research features only; the study cannot validate clinical risk scores, predictive biomarkers, or countermeasures. A five-cosmonaut cohort is hypothesis-generating.

## 7. Limitations and interpretation rules

- Small cohort: five cosmonauts and four controls.
- Unequal and non-time-matched follow-up schedules constrain direct comparisons.
- Read subsampling and sequencing depth affect detection and abundance estimates.
- Read-based estimates are not absolute B-cell counts.
- Non-detection in a library does not establish biological absence.
- Annotation and productivity parsing require validation before productivity-dependent endpoints are interpreted.
- Flight/ground differences cannot isolate microgravity from radiation, habitat, stress, and other mission-associated factors.
- The analysis is observational and does not establish causality.
- No candidate feature should be called a validated clinical biomarker.

## 8. Phase 2 schedule

| Period | Planned work |
|---|---|
| April 2027 | Freeze source manifest, checksums, and participant/timepoint crosswalk |
| May–June 2027 | Full-depth processing; validate IgM selection, IgBLAST parsing, and productivity rules |
| July 2027 | Prespecify clonotype definitions and primary/secondary endpoints; complete sensitivity design |
| August–September 2027 | Participant-resolved persistence, turnover, overlap, and recovery analyses |
| October 2027 | Robustness, uncertainty, and limitation analyses; generate figures and tables |
| November 2027 | Manuscript drafting and reproducibility package |
| December 2027 | Final manuscript, code/data release review, and journal submission if supported |

## 9. Reproducibility and data stewardship

Do not commit raw FASTQ files or restricted source data. Commit code, permitted derived outputs, manifests, checksums, reference-version details, and clear provenance. Cite OSDR, GeneLab, PRJNA627324, and the source publication. Keep the Precision Health and Space Crops analyses and submissions separate.

## 10. Submission record

The final Precision Health proposal is maintained in private working storage. The public repository records the research plan and reproducibility status; it does not contain the private submission PDF and does not claim that a DrivenData upload has occurred.


## 11. Repository evidence package (28 December 2026)

The committed [Precision Health evidence package](../outputs/precision_health/README.md) contains:

- aggregate V/D/J and complete V/D/J pilot assignment counts and rates;
- the 66,000-read productivity-field classification audit;
- aggregate crosswalk validation counts (33/33 run-to-sample, participant, and group checks);
- two scalable SVG figures with publication-style captions.

The figures are based only on aggregate values reproduced in Notebook 05's source-validation output. No 33-point run-level plot, participant trajectory, clonotype result, or full-depth biological conclusion is represented. The row-level crosswalk CSV remains unavailable and is not fabricated.