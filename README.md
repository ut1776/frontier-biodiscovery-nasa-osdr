# Frontier BioDiscovery

**Research program:** Space biology, crop resilience, and astronaut health using NASA Open Science Data Repository (OSDR) data.

Frontier BioDiscovery is developing two independent research proposals for DrivenData's *Data to Discovery: Advancing Space Crops & Astronaut Health* challenge. The work begins with a structured review of OSDR study metadata and proceeds to analysis only after suitable studies, measurements, controls, and sample structures have been confirmed.

## Research tracks

1. **Space Crops** — identify molecular and physiological features associated with plant responses to spaceflight or spaceflight-like conditions, with the long-term goal of informing reliable food production beyond Earth.
2. **Precision Health** — identify biological patterns relevant to human health and resilience during spaceflight, using appropriate human and model-organism OSDR studies.

The two tracks will have separate research questions, evidence bases, methods, and competition submissions. Shared code and documentation may support both.

## Repository structure

- `docs/` — research strategy and submission schedule.
- `notebooks/` — reproducible OSDR discovery and track-specific analysis.
- `space_crops/` — working materials for the Space Crops research track.
- `precision_health/` — working materials for the Precision Health research track.
- `outputs/` — derived tables and figures, with provenance documented.
- `submission/` — submission preparation materials. Final proposal PDFs should be prepared privately and uploaded to DrivenData, not published here before the competition deadline.

## Getting started

Open `notebooks/01_osdr_study_discovery.ipynb` in Jupyter or a browser-based notebook service. It queries the public NASA OSDR Biological Data API for dataset and sample metadata. It does not assume that preliminary accession leads are relevant; study suitability must be established from returned metadata and source records.

Install dependencies from `requirements.txt`.

## Data and research principles

- NASA OSDR is the primary source of biological datasets.
- Every proposal will identify at least one OSDR dataset and cite it according to OSDR guidance.
- Study design, organism, tissue, assay, mission or analog condition, controls, and sample structure will be considered before selecting datasets.
- Studies will not be combined merely because they share a broad topic. Differences in hardware, protocols, growth conditions, assays, and controls must be considered.
- Analyses and conclusions will distinguish observed associations from causal claims.
- Code, derived outputs, and methods will be documented to support reproducibility.
- Any use of AI tools in a competition submission will be disclosed in the required AI use statement. Competition data will not be sent to third-party hosted models or inference services unless the competition and data terms expressly permit it.

## Competition submissions

The challenge permits entry in one or both tracks. Frontier BioDiscovery intends to prepare **two separate submissions**, one for each track. Each submission is a single PDF containing the proposed research, Phase 2 plan, AI use statement, and references.

- [DrivenData problem description](https://www.drivendata.org/competitions/314/data-to-discovery-propose/page/996/)
- [NASA OSDR](https://osdr.nasa.gov/)
- [OSDR Biological Data API](https://visualization.osdr.nasa.gov/biodata/api/)

## Current status

This repository contains project infrastructure and initial research planning. It does not yet report biological findings or claim that any candidate dataset has been validated for either proposal.
