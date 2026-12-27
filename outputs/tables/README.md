# Derived Tables

This directory contains reproducible, derived tabular outputs from the Frontier BioDiscovery NASA OSDR analysis.

## Planned contents

### OSD-971 — Primary Space Crops study
- Sample inventory and metadata validation.
- Flight/ground, tissue, and genotype group counts.
- Sequencing and quality-control summaries.
- Differential-expression and interaction-model result tables when completed.

### OSD-678 — Supporting pilot study
- Differential-expression summary tables.
- Directional gene ontology enrichment results.
- Sample/group summary tables.
- PCA coordinates and explained-variance summaries.

## Data and provenance rules

- Do not commit raw FASTQ files or other large source datasets here.
- Preserve source study identifiers, analysis notebook, and generation date in accompanying metadata or filenames.
- Clearly distinguish exploratory pilot results from confirmatory or primary-study results.
- Do not describe OSD-678 pilot findings as validation of the OSD-971 polyamine hypothesis.
- Prefer CSV for portable tabular outputs; include a concise data dictionary where column meanings are not self-evident.

Only place outputs in this directory after they have been generated and checked in the corresponding notebook.
