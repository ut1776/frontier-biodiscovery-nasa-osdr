# Precision Health — Individual IgM Antibody-Repertoire Dynamics

**Frontier BioDiscovery | DrivenData: Data to Discovery — Precision Health**

## Proposed research

**Title:** *Individual IgM Antibody-Repertoire Dynamics During Long-Duration Spaceflight*

**Research question:** How do individual IgM antibody repertoires change across preflight, in-flight, and postflight sampling, and which repertoire features distinguish shared responses from participant-specific trajectories?

The proposal uses a participant-resolved reanalysis of **OSD-316 / GLDS-316 / PRJNA627324**. Its focus is clonotype persistence and turnover, shared versus individual-specific temporal patterns, and baseline-relative postflight recovery. The original OSD-316 publication is acknowledged; this project does not claim first discovery of repertoire changes during spaceflight.

## Dataset

- Five cosmonauts and four ground controls.
- 33 sequencing runs associated with the study.
- Six collection windows spanning preflight, in-flight, and postflight observations.
- Source study DOI: [10.26030/52jr-2e46](https://doi.org/10.26030/52jr-2e46).
- Public study data and metadata remain subject to NASA OSDR and source-repository terms.

## Pilot and metadata validation

A deterministic pilot sampled 2,000 reads from each of the 33 runs (66,000 reads total). Reads were processed using IgBLAST 1.22.0 and OGRDB human immunoglobulin germline reference release 10 (2026; 240 reference sequences: 202 V, 31 D, 7 J).

| Pilot measure | Result |
|---|---:|
| Mean V assignment | 99.9955% |
| Mean D assignment | 96.5909% |
| Mean J assignment | 99.8970% |
| Complete V/D/J assignment | 96.4939% |
| Parsed productivity YES | 0 |
| Parsed productivity NO | 5,748 |
| UNCLASSIFIED | 60,252 |

The unclassified productivity field is a technical limitation requiring validation of output parsing, sequence orientation, junction/frame interpretation, stop-codon logic, and the precise productivity definition. It must not be interpreted as biological nonproductivity.

A subsequent accession-based ENA-to-OSDR audit reported **33/33 run-to-sample matches, 33/33 participant agreements, and 33/33 group agreements**. This repository now includes the aggregate validation summary, but not the row-level `osd316_accession_based_sample_crosswalk.csv`; participant identifiers and per-run mappings have not been synthesized. See the [evidence package](../outputs/precision_health/README.md) and its provenance notes.

## Analysis boundaries

- The 66,000-read result is a deterministic pilot subsample, not a full-depth analysis.
- Read-based abundance and diversity summaries are not absolute B-cell counts.
- V/D/J germline gene-usage diversity is not interchangeable with unique clonotype diversity.
- A clonotype not detected in a sampled library is not necessarily biologically absent.
- Five cosmonauts and four controls limit population-level inference.
- Follow-up schedules are not fully time-matched between cosmonauts and controls.
- Flight-versus-ground comparisons cannot isolate microgravity from other spaceflight-associated exposures.
- Candidate repertoire features are research endpoints, not validated clinical biomarkers.

## Notebooks

The current exploratory notebooks are in [`notebooks/Precision Health/`](../notebooks/Precision%20Health/):

1. OSDR dataset discovery.
2. Study-design and data audit.
3. Astronaut biomarker analysis.
4. Spaceflight nutrition cross-study validation.
5. Integrated findings and mission implications.

Notebook 05 contains an earlier source-validation snapshot in which participant mapping was not yet available. The later 33/33 crosswalk result supersedes that status; the corresponding crosswalk artifact should be committed before the notebook is treated as the authoritative, fully reproducible analysis record.

## Phase 2 plan

The proposed April–December 2027 work will prioritize:

1. Commit and independently re-run the accession-based participant/timepoint crosswalk.
2. Process the full available sequencing depth with version-pinned tools and reference databases.
3. Resolve IgM-specific annotation, productivity, orientation, junction, frame, and stop-codon handling before biological interpretation.
4. Prespecify clonotype-level persistence, turnover, overlap, diversity, and baseline-relative recovery endpoints.
5. Separate participant-level trajectories from group-level descriptive summaries; report effect sizes and uncertainty with small-sample caveats.
6. Run sensitivity analyses for read depth, filtering, annotation definitions, and non-detection.
7. Publish code, permitted derived data, figures, tables, and provenance; prepare a manuscript only if the results support a defensible contribution.

## Submission status

The Precision Health proposal is maintained as a separate competition submission from Space Crops. The final proposal PDF and submission-only materials remain in private working storage. This public repository does not claim that the proposal has been uploaded to DrivenData.


## Figures and derived tables

The repository evidence package includes publication-style SVG figures for assignment performance and the productivity-field parsing audit, plus machine-readable CSV summaries and captions. These figures intentionally use aggregate pilot values; they do not imply run-level or participant-level visualizations. Open [Figure 1](../outputs/precision_health/figures/fig01_osd316_igh_assignment_rates.svg) and [Figure 2](../outputs/precision_health/figures/fig02_osd316_productivity_parse.svg).