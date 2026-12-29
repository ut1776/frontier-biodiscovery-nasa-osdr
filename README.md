# Frontier BioDiscovery

<p align="center">
  <strong>Two research tracks. One mission: make space exploration more sustainable and protect crew health.</strong><br/>
  <a href="https://www.drivendata.org/competitions/314/data-to-discovery-propose/">DrivenData · Data to Discovery</a> &nbsp;|&nbsp;
  <a href="https://osdr.nasa.gov/">NASA Open Science Data Repository</a> &nbsp;|&nbsp;
  <a href="docs/quickstart.md">Start here: project tutorial</a>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/ut1776/frontier-biodiscovery-nasa-osdr/main/assets/space-crops-growth.svg" alt="Conceptual animated illustration of plants growing in a space habitat" width="49%"/>
  <img src="https://raw.githubusercontent.com/ut1776/frontier-biodiscovery-nasa-osdr/main/assets/precision-health-repertoire.svg" alt="Conceptual animated illustration of IgM antibodies and mission sampling phases" width="49%"/>
</p>

<p align="center"><em>Both visuals are conceptual illustrations, not NASA photographs, measured biological trajectories, or experimental results.</em></p>

**Frontier BioDiscovery** is an independent research effort using public NASA space-biology datasets to investigate two separate questions: how plants respond to spaceflight, and how human antibody repertoires vary across long-duration missions. The project is participating in DrivenData's **Data to Discovery: Advancing Space Crops & Astronaut Health** challenge.

> **NASA connection, stated accurately:** NASA operates the Open Science Data Repository (OSDR) as part of its Biological and Physical Sciences research ecosystem. The DrivenData challenge is administered under a contract for NASA's Center of Excellence for Collaborative Innovation. Frontier BioDiscovery is an independent participant team—not a NASA office, NASA employee group, NASA contractor, or NASA-endorsed research team.

[![Competition](https://img.shields.io/badge/Competition-Data%20to%20Discovery-153e75?style=for-the-badge)](https://www.drivendata.org/competitions/314/data-to-discovery-propose/)
[![NASA OSDR](https://img.shields.io/badge/Data-NASA%20OSDR-0b6e99?style=for-the-badge)](https://osdr.nasa.gov/)
[![Research tracks](https://img.shields.io/badge/Tracks-Space%20Crops%20%2B%20Precision%20Health-247a58?style=for-the-badge)](docs/research_strategy.md)
[![Validation](https://img.shields.io/badge/CI-Artifact%20checks-blue?style=for-the-badge)](https://github.com/ut1776/frontier-biodiscovery-nasa-osdr/actions)

## Project readiness snapshot

The repository is maintained as an open research workspace. **Documentation and artifact-structure checks are current; the scientific work and competition submission are not represented as complete.** The following boundaries are intentional:

- **Space Crops:** OSD-971 / GLDS-791 is the primary study. Sample/assay inventory validation is documented, but the primary raw-count differential-expression interaction analysis is not complete. OSD-678 / GLDS-612 figures are a separate exploratory pilot only.
- **Precision Health:** the 66,000-read pilot and aggregate 33/33 accession-audit counts are documented. The row-level ENA-to-OSDR crosswalk and validation log are not committed, so the audit is not independently reproducible from this repository. The productivity parser's 60,252 UNCLASSIFIED records remain an unresolved technical issue, not a biological finding.
- **Submission:** proposal PDFs are maintained outside this public repository. This repository does not assert that either track's PDF has been uploaded to DrivenData; confirm each track's submission receipt on the competition platform.
- **Automation:** GitHub Actions checks repository structure, required figure assets, remote and local README image links, notebook JSON, derived CSV structure, SVG XML, and any proposal PDFs committed under `submission/`. Private proposal PDFs are not accessible to this public-repository workflow. CI does not execute notebooks, reproduce biological analyses, validate scientific interpretations, or verify competition uploads.

See [the final readiness and handoff checklist](docs/final_readiness.md) for the remaining evidence required before scientific and submission completion.

## What is Data to Discovery?

The challenge asks researchers to reuse existing OSDR data to generate **new, publishable findings** relevant to future human spaceflight. It has two tracks:

| 🌱 Space Crops | 🧬 Precision Health |
|---|---|
| Find genetic, environmental, or systems-level insights that may improve crop reliability, nutrition, or yield on long missions. | Find candidate biomarkers, predictive models, or countermeasure targets that may improve individual risk assessment and resilience in spaceflight. |
| Our focus: Arabidopsis thaliana gene-expression responses under spaceflight-related conditions. | Our focus: individual IgM antibody-repertoire dynamics across preflight, in-flight, and postflight sampling. |

**Competition website:** [Data to Discovery — official DrivenData competition page](https://www.drivendata.org/competitions/314/data-to-discovery-propose/)

**Current Phase 1 deadline:** February 23, 2027, 11:59 p.m. UTC. The published challenge roadmap describes proposal development in Phase 1, preliminary analysis in Phase 2A (April–July 2027), and open-access manuscript preparation in Phase 2B (August–December 2027). See the official page for current rules and dates.

## Why this is a real NASA space-biology research effort

NASA's OSDR is a U.S. government research-data resource—not a generic space-themed dataset collection. NASA describes OSDR as a repository for biological and environmental data from spaceflight and space-relevant experiments, including omics, physiological, phenotypic, behavioral, bioimaging, and environmental information. It supports reuse of research to inform fundamental biology and future exploration.

- [NASA Science — About OSDR](https://science.nasa.gov/biological-physical/data/osdr/)
- [NASA TechPort — Open Science Data Repository project](https://techport.nasa.gov/projects/145034)
- [NASA — Space Biology and Plant Biology](https://science.nasa.gov/biological-physical/focus-areas/plant-biology/)
- [NASA — Vegetable Production System (Veggie)](https://science.nasa.gov/mission/veggie/)
- [NASA — Advanced Plant Habitat](https://science.nasa.gov/mission/advanced-plant-habitat/)

NASA's Veggie and Advanced Plant Habitat are actual plant-research facilities aboard the International Space Station. They help researchers study plant growth in microgravity and the potential role of fresh crops in future space food systems. The OSD-971 study record identifies NASA as a sponsoring agency and lists support from the NASA Space Biology Program (grant 80NSSC19K1483), alongside other support. The competition itself is administered by DrivenData via a contract for [NASA's Center of Excellence for Collaborative Innovation](https://www.nasa.gov/).

**What our team does:** reanalyze existing public records and data, document methods, and develop reproducible research. We do not operate ISS experiments or claim that NASA has reviewed or endorsed our conclusions.

## Our research tracks

### 1. Space Crops — plant response and crop resilience

<p align="center">
  <img src="https://raw.githubusercontent.com/ut1776/frontier-biodiscovery-nasa-osdr/main/assets/space-crops-growth.svg" alt="Illustrative space crop growth animation" width="82%"/>
</p>

**Primary study — [OSD-971 / GLDS-791](https://osdr.nasa.gov/bio/repo/data/studies/OSD-971)**

- *Genetic alterations of the putrescine metabolic pathway attenuate plant responses to spaceflight.*
- Organism: *Arabidopsis thaliana*.
- Assay: RNA sequencing / transcription profiling.
- Mission context: APEX-08, International Space Station, Veggie platform.
- Research focus: whether altered putrescine metabolism is associated with different transcriptional responses under spaceflight conditions, including pathways related to stress and photosynthesis.

**Separate supporting pilot — [OSD-678 / GLDS-612](https://osdr.nasa.gov/bio/repo/data/studies/OSD-678)**

- CARA (Characterizing Arabidopsis Root Attractions) study.
- Examines genotype and light-condition patterns in Arabidopsis grown aboard the ISS.
- The committed pilot figures below come from OSD-678—not OSD-971.
- OSD-678 is not pooled with OSD-971 and is not presented as independent confirmation of the OSD-971 hypothesis.

#### Space Crops — existing exploratory figures

These figures are from the OSD-678 supporting pilot. They are descriptive/exploratory and should not be interpreted as final OSD-971 results.

| Experimental design and sample structure | Sample-level PCA |
|---|---|
| ![OSD-678 experimental design](https://raw.githubusercontent.com/ut1776/frontier-biodiscovery-nasa-osdr/main/outputs/figures/rna_seq_experimental_design.png) | ![OSD-678 sample PCA](https://raw.githubusercontent.com/ut1776/frontier-biodiscovery-nasa-osdr/main/outputs/figures/rna_seq_sample_pca.png) |

| Differential expression overview | Directional GO enrichment |
|---|---|
| ![Differential expression by genotype and light](https://raw.githubusercontent.com/ut1776/frontier-biodiscovery-nasa-osdr/main/outputs/figures/differential_expression_by_genotype_light.png) | ![Directional GO enrichment heatmap](https://raw.githubusercontent.com/ut1776/frontier-biodiscovery-nasa-osdr/main/outputs/figures/directional_go_enrichment_heatmap.png) |

| Recurrent biological processes | Representative gene-expression changes |
|---|---|
| ![Recurrent biological processes](https://raw.githubusercontent.com/ut1776/frontier-biodiscovery-nasa-osdr/main/outputs/figures/recurrent_biological_processes.png) | ![Representative gene expression changes](https://raw.githubusercontent.com/ut1776/frontier-biodiscovery-nasa-osdr/main/outputs/figures/representative_gene_expression_changes.png) |

[Browse all Space Crops figures](outputs/figures/) · [Space Crops research notes](space_crops/README.md)

### 2. Precision Health — individual IgM antibody-repertoire dynamics

<p align="center">
  <img src="https://raw.githubusercontent.com/ut1776/frontier-biodiscovery-nasa-osdr/main/assets/precision-health-repertoire.svg" alt="Illustrative antibody repertoire animation" width="82%"/>
</p>

**Primary study — [OSD-316 / GLDS-316 / PRJNA627324](https://osdr.nasa.gov/bio/repo/data/studies/OSD-316)**

- Original study: *Plasticity of the human IgM repertoire in response to a long-term spaceflight.*
- The source study describes IgM repertoire sequencing from five cosmonauts at preflight, in-flight, and postflight sampling windows, with control subjects.
- Our proposed reanalysis emphasizes participant-resolved clonotype persistence and turnover, shared versus individual trajectories, and baseline-relative postflight recovery.
- This is a small observational dataset; it cannot support broad population-level or causal conclusions by itself.

#### Precision Health — pilot evidence figures

| IGH germline assignment rates | Productivity-field parsing audit |
|---|---|
| ![OSD-316 IGH assignment rates](https://raw.githubusercontent.com/ut1776/frontier-biodiscovery-nasa-osdr/main/outputs/precision_health/figures/fig01_osd316_igh_assignment_rates.svg) | ![OSD-316 productivity parse audit](https://raw.githubusercontent.com/ut1776/frontier-biodiscovery-nasa-osdr/main/outputs/precision_health/figures/fig02_osd316_productivity_parse.svg) |

The deterministic pilot processed 2,000 reads from each of 33 sequencing runs (66,000 reads total) using IgBLAST 1.22.0 and OGRDB human IGH reference release 10. Complete V/D/J assignment was 96.4939%. The initial productivity-field parse classified 60,252 reads as **UNCLASSIFIED**; this is an unresolved technical parsing/annotation limitation, not evidence of biological nonproductivity.

A subsequent working-analysis audit reported 33/33 ENA-to-OSDR run/sample matches and 33/33 participant- and group-label agreements. Only aggregate counts are currently public; the row-level crosswalk and validation log are still required for independent reproduction. Participant-level trajectories and clinical biomarkers have not been established.

[Open the Precision Health evidence package](outputs/precision_health/README.md) · [Read the detailed research record](docs/precision_health_research.md)

## Learn: a short tutorial

New to space biology or OSDR? Start with **[docs/quickstart.md](docs/quickstart.md)**. It explains the challenge, the NASA connection, the datasets used here, and how to explore the data.

Official learning resources maintained by NASA's OSDR team:

1. [OSDR Tutorials — full documentation](https://osdr-tutorials.readthedocs.io/en/latest/)
2. [Access data in OSDR](https://osdr-tutorials.readthedocs.io/en/latest/pages/guides/access_osdr_data.html)
3. [Navigate an OSDR study page](https://osdr-tutorials.readthedocs.io/en/latest/pages/guides/navigate_an_osdr_study_page.html)
4. [Explore data visualizations](https://osdr-tutorials.readthedocs.io/en/latest/pages/guides/data_visualization_portal.html)
5. [NASA OSDR Visualization Portal](https://visualization.osdr.nasa.gov/)

### A beginner's workflow

1. **Understand the question:** choose Space Crops or Precision Health; keep their evidence separate.
2. **Open the source record:** use the OSDR study links above and verify the study ID, version, DOI, organism, assay, samples, and project metadata.
3. **Inspect the files:** distinguish raw reads/counts from processed data and metadata; record source versions and retrieval dates.
4. **Reproduce the analysis:** use the relevant notebooks and documented dependencies in this repository.
5. **Interpret cautiously:** exploratory figures are not proof of causality, clinical utility, or operational readiness. Report limitations and validation status alongside results.

## Repository map

| Path | Purpose |
|---|---|
| [space_crops/](space_crops/) | Space Crops track notes and dataset separation |
| [precision_health/](precision_health/) | Precision Health track notes |
| [notebooks/](notebooks/) | Reproducible and exploratory analysis notebooks |
| [outputs/figures/](outputs/figures/) | Space Crops OSD-678 pilot figures |
| [outputs/precision_health/](outputs/precision_health/) | Precision Health aggregate tables, SVG figures, and captions |
| [docs/quickstart.md](docs/quickstart.md) | Plain-language project and OSDR tutorial |
| [docs/research_strategy.md](docs/research_strategy.md) | Two-track research strategy |
| [docs/submission_plan.md](docs/submission_plan.md) | Competition planning |

## Reproducibility and scientific safeguards

- Install shared dependencies with `python -m pip install -r requirements.txt`.
- GitHub Actions validates notebook JSON structure and derived CSV syntax/column consistency. It does not execute notebooks, rerun the biology, or validate scientific conclusions.
- Do not commit raw FASTQ files, restricted data, credentials, or private competition materials.
- Keep plant and human evidence separate; do not infer human outcomes from plant datasets.
- Do not infer causality from observational flight/ground comparisons.
- Do not label candidate molecular features as validated clinical biomarkers or operational countermeasures without independent validation.
- AI assistance is disclosed in the competition proposal materials.

## Competition and official sources

- **Competition:** [DrivenData — Data to Discovery](https://www.drivendata.org/competitions/314/data-to-discovery-propose/)
- **Challenge overview:** [OSDR Data to Discovery Challenge site](https://osdr.datatodiscoverychallenge.com/)
- **NASA OSDR:** [NASA Science — OSDR](https://science.nasa.gov/biological-physical/data/osdr/)
- **NASA OSDR project listing:** [NASA TechPort — OSDR](https://techport.nasa.gov/projects/145034)
- **NASA plant research:** [Plant Biology Program](https://science.nasa.gov/biological-physical/focus-areas/plant-biology/)
- **NASA OSDR tutorials:** [OSDR Tutorials](https://osdr-tutorials.readthedocs.io/en/latest/)

---

*Frontier BioDiscovery is an independent participant research project using publicly available NASA OSDR data. NASA and DrivenData names are used to identify the source program and competition; no NASA endorsement is implied. Conceptual animations are original explanatory illustrations, not NASA imagery or scientific results.*
