# A short guide to Data to Discovery and this repository

## What is this challenge?

[Data to Discovery: Advancing Space Crops & Astronaut Health](https://www.drivendata.org/competitions/314/data-to-discovery-propose/) is a DrivenData research challenge that asks participants to reuse public datasets in NASA's Open Science Data Repository (OSDR) to develop new, publishable findings. It has two independent tracks:

- **Space Crops:** discover genetic, environmental, or systems-level insights that could improve crop reliability, nutrition, or yield during long missions.
- **Precision Health:** identify candidate biomarkers, predictive models, or countermeasure targets that could improve individual risk assessment and resilience during spaceflight.

The competition is administered by DrivenData under a contract for NASA's Center of Excellence for Collaborative Innovation. NASA OSDR is a NASA research-data infrastructure; Frontier BioDiscovery is an independent participant team, not a NASA office, contractor, or officially endorsed NASA research group.

## What is NASA OSDR?

NASA's Open Science Data Repository brings together space-life-science datasets and associated metadata, including omics, physiological, phenotypic, environmental, and other measurements from spaceflight and ground-analog studies. Its GeneLab component hosts omics datasets. OSDR's shared metadata standards make it possible to find, compare, and reanalyze studies.

NASA's OSDR overview: https://science.nasa.gov/biological-physical/data/osdr/

## Why does it matter to real missions?

NASA studies plant growth in microgravity because fresh crops may supplement packaged food and contribute to crew well-being on longer missions. NASA's Veggie system and Advanced Plant Habitat are real plant-research facilities on the International Space Station. Precision-health research addresses the challenge of understanding individual biological responses during spaceflight, where protecting crew health is essential to exploration.

This repository analyzes existing public data. It does not conduct experiments aboard the ISS.

## How to explore the source data

1. Open the [NASA OSDR repository](https://osdr.nasa.gov/).
2. Use the [official OSDR access tutorial](https://osdr-tutorials.readthedocs.io/en/latest/pages/guides/access_osdr_data.html) to search by keyword, study ID, organism, assay, and project type.
3. Open a study page and inspect its description, study identifiers, DOI, organisms, assays, samples, protocols, publications, and available files. NASA's [study-page tutorial](https://osdr-tutorials.readthedocs.io/en/latest/pages/guides/navigate_an_osdr_study_page.html) explains those sections.
4. Use the [OSDR visualization tutorial](https://osdr-tutorials.readthedocs.io/en/latest/pages/guides/data_visualization_portal.html) to explore available processed omics data and plots. The portal can provide PCA, heatmaps, volcano plots, differential-expression tables, and enrichment visualizations where supported.
5. Record the study version, DOI, sample metadata, source-file provenance, and software versions before analysis.

### Datasets used in this project

| Research track | Study | What it contains |
|---|---|---|
| Space Crops — primary | [OSD-971 / GLDS-791](https://osdr.nasa.gov/bio/repo/data/studies/OSD-971) | Arabidopsis thaliana RNA-seq investigating altered putrescine metabolism and plant responses to spaceflight; associated with the ISS Veggie platform. |
| Space Crops — supporting pilot | [OSD-678 / GLDS-612](https://osdr.nasa.gov/bio/repo/data/studies/OSD-678) | CARA Arabidopsis RNA-seq study examining genotype and light conditions in spaceflight. Kept separate from OSD-971. |
| Precision Health | [OSD-316 / GLDS-316](https://osdr.nasa.gov/bio/repo/data/studies/OSD-316) | Human IgM antibody-repertoire sequencing from five cosmonauts across preflight, in-flight, and postflight sampling, with control subjects. |

## What does Frontier BioDiscovery do?

The repository keeps two research tracks separate:

- **Space Crops:** evaluates plant transcriptomic responses, with OSD-971 as the primary study and OSD-678 as a distinct supporting pilot.
- **Precision Health:** develops a participant-resolved reanalysis plan for IgM repertoire persistence, turnover, and recovery using OSD-316.

The repository includes notebooks, derived tables, figures, source links, and validation checks. Some outputs are exploratory. In particular, OSD-678 pilot figures are not confirmatory evidence for OSD-971, and the Precision Health pilot does not yet establish participant-level biological trajectories or clinical biomarkers.

## A suggested learning path

- Start with the [competition problem description](https://www.drivendata.org/competitions/314/data-to-discovery-propose/).
- Read the [NASA OSDR overview](https://science.nasa.gov/biological-physical/data/osdr/).
- Follow the [OSDR tutorials](https://osdr-tutorials.readthedocs.io/en/latest/).
- Explore the three study records linked above.
- Browse this repository's [notebooks](../notebooks/), [Space Crops evidence figures](../outputs/figures/), and [Precision Health evidence package](../outputs/precision_health/).

## Important distinction

The competition is NASA-connected through its data source and its administration contract for NASA's Center of Excellence for Collaborative Innovation. This does **not** mean NASA employs, directs, endorses, or has validated the work of every participating team. The repository's results and interpretations are the responsibility of the independent project team.
