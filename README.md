# Frontier BioDiscovery

**NASA Open Science Data Repository (OSDR) research | DrivenData: Data to Discovery — Space Crops & Precision Health**

Frontier BioDiscovery is an independent, reproducible research project using NASA OSDR studies to investigate biological responses associated with spaceflight. The repository maintains **two distinct research tracks** with separate questions, datasets, analyses, and competition proposals.

## Research tracks

| Track | Research focus | Primary study | Status |
|---|---|---|---|
| [Space Crops](space_crops/README.md) | Genotype-by-flight-by-tissue transcriptional responses in Arabidopsis | OSD-971 / GLDS-791; OSD-678 / GLDS-612 is a separate supporting pilot | Proposal and exploratory validation work maintained separately |
| [Precision Health](precision_health/README.md) | Individual IgM antibody-repertoire dynamics during long-duration spaceflight | OSD-316 / GLDS-316 / PRJNA627324 | Proposal prepared; source-level pilot and metadata validation documented |

The two tracks are **not pooled**. Plant-model findings are not treated as evidence of human outcomes, and the Precision Health proposal does not claim that the Space Crops datasets validate human immune findings.

## Precision Health — current research question

**How do individual IgM antibody repertoires change across preflight, in-flight, and postflight sampling, and which repertoire features distinguish shared responses from participant-specific trajectories?**

The proposal, *Individual IgM Antibody-Repertoire Dynamics During Long-Duration Spaceflight*, focuses on participant-resolved temporal patterns in clonotype persistence and turnover and baseline-relative postflight recovery. It acknowledges the original OSD-316 publication and does not claim first discovery of spaceflight-associated repertoire changes. The proposed contribution is a reproducible, participant-level reanalysis with a distinct emphasis on persistence, turnover, and individual recovery trajectories.

### Precision Health evidence and safeguards

- **Primary dataset:** OSD-316 / GLDS-316 / PRJNA627324; DOI [10.26030/52jr-2e46](https://doi.org/10.26030/52jr-2e46).
- **Study design:** five cosmonauts, four ground controls, 33 sequencing runs, and six collection windows spanning preflight, in-flight, and postflight observations.
- **Pilot processing:** 2,000 deterministically sampled reads per run (66,000 total), processed with IgBLAST 1.22.0 and OGRDB human immunoglobulin germline reference release 10.
- **Pilot annotation:** mean V, D, and J assignment rates of 99.9955%, 96.5909%, and 99.8970%, respectively; complete V/D/J assignment was 96.4939%.
- **Productivity caveat:** the initial parsed productivity field yielded 0 YES, 5,748 NO, and 60,252 UNCLASSIFIED records. The large unclassified fraction is an annotation/parsing limitation requiring explicit resolution; it is not evidence that those reads are biologically nonproductive.
- **Metadata crosswalk:** a subsequent working-analysis ENA-to-OSDR audit reported 33/33 run-to-sample matches and 33/33 participant- and group-label agreements. These are aggregate counts only; the row-level crosswalk and validation log are not yet public, so independent reproduction remains outstanding and is a Phase 2 gate.
- **Inference limits:** five cosmonauts and four controls do not support broad population-level or causal claims. Unequal follow-up schedules, read subsampling, and assay/metadata limitations must remain explicit. Read-based estimates are not absolute B-cell counts, and non-detection is not proof of biological absence.

The detailed evidence ledger, current status, and Phase 2 analysis plan are in [docs/precision_health_research.md](docs/precision_health_research.md). The repository now also contains a [Precision Health evidence package](outputs/precision_health/README.md) with aggregate CSV tables, scalable SVG figures, captions, and provenance notes. The crosswalk summary records the reported 33/33 checks; the row-level crosswalk CSV remains outstanding.

### Precision Health notebooks

1. [OSDR dataset discovery](<notebooks/Precision%20Health/01-nasa-osdr-precision-health-dataset-discovery.ipynb>)
2. [Study-design and data audit](<notebooks/Precision%20Health/02-astronaut-health-study-design-and-data-audit.ipynb>)
3. [Astronaut biomarker analysis](<notebooks/Precision%20Health/03-astronaut-health-and-biomarker-analysis.ipynb>)
4. [Spaceflight nutrition cross-study validation](<notebooks/Precision%20Health/04-spaceflight-nutrition-cross-study-validation.ipynb>)
5. [Integrated findings and mission implications](<notebooks/Precision%20Health/05-precision-health-integrated-findings-mission.ipynb>)

Notebook 05 is an exploratory synthesis and includes an earlier OSD-316 participant-mapping status. A subsequent working-analysis audit reported 33/33 run-to-sample matches, 33/33 participant agreements, and 33/33 group agreements. The repository includes aggregate validation counts only; the row-level crosswalk CSV is still outstanding. Do not treat the notebook's earlier “mapping not available” output as the current status.

## Space Crops

The Space Crops workstream remains separate:

- **Primary study — OSD-971 / GLDS-791:** Arabidopsis RNA-seq across flight/ground conditions, root/shoot tissues, and six genotype labels.
- **Supporting pilot — OSD-678 / GLDS-612:** a separate Arabidopsis leaf RNA-seq study. It is not pooled with OSD-971 and does not independently validate the primary hypothesis.
- The planned genotype-by-flight-by-tissue interaction remains a hypothesis until the primary OSD-971 count analysis is completed.

See [space_crops/README.md](space_crops/README.md) and the existing [Space Crops research strategy](docs/research_strategy.md).

## Reproducibility

The notebooks are designed for Jupyter-compatible environments. A GitHub Actions workflow validates notebook JSON structure and the syntax/column consistency of derived CSV artifacts on pushes and pull requests. This is a lightweight artifact-integrity check; it does not rerun the biological analyses or validate scientific conclusions. Install the shared Python dependencies with:

```bash
python -m pip install -r requirements.txt
```

Notebooks may retrieve public metadata or source data from NASA OSDR and other public repositories. Re-runs require network access where applicable and may differ as upstream records or annotations change. Record retrieval dates, accession identifiers, software versions, and source-file provenance.

## Data stewardship and responsible interpretation

- Do not commit raw FASTQ files, restricted data, credentials, or private competition materials.
- Keep source datasets and derived outputs distinguishable; this repository's code does not change NASA source-data reuse terms.
- Preserve study, assay, sample, participant, and sequencing-run identifiers.
- Keep human, animal, and plant evidence categories separate.
- Do not infer causality from observational flight/ground comparisons.
- Do not present candidate molecular features as validated clinical biomarkers or operational countermeasures without independent validation.
- AI assistance used in preparing competition materials is disclosed in each proposal's AI use statement.

## Competition submissions

Space Crops and Precision Health are maintained as **separate proposals and separate submissions**. Proposal PDFs and submission-only materials remain in private working storage rather than this public repository. This repository does not claim that either proposal has been uploaded to DrivenData.

- [DrivenData — Data to Discovery](https://www.drivendata.org/competitions/314/data-to-discovery-propose/page/996/)
- [NASA Open Science Data Repository](https://osdr.nasa.gov/)
- [OSDR Biological Data API](https://visualization.osdr.nasa.gov/biodata/api/)
