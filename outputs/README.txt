FRONTIER BIODISCOVERY
NASA OSDR DERIVED OUTPUTS

PRIMARY STUDY
OSD-971 / GLDS-791 — Arabidopsis RNA-seq
Flight/ground; root/shoot; six genotype labels.

SUPPORTING PILOT
OSD-678 / GLDS-612 — Arabidopsis leaf RNA-seq
Flight/ground; genotype; light conditions.

The OSD-971 outputs currently document sample/assay metadata
validation and sequencing-file inventory in notebook 02.
A completed OSD-971 differential-expression interaction model
is not included in this archive.

The OSD-678 outputs are separate exploratory pilot results.
Notebook 03 uses NASA-provided processed expression and
differential-expression resources for downstream analyses.
It is not an independent raw-FASTQ reproduction.

CONTENTS
- NASA_OSD678_normalized.csv and NASA_OSD678_contrasts.csv:
  processed source tables retained for the pilot workflow.
- tables/: derived sample, GO, gene-recurrence, and PCA tables.
- figures/: exploratory plots and experimental-design figures.
- contrast_map.json and current_go_ids.txt: pilot analysis
  definitions and GO identifier resources.
- file_manifest.json: inventory of files committed in outputs/
  (the manifest does not list itself).

INTERPRETATION
- Pilot GO categories are hierarchical and overlapping.
- Significant directional GO rows across contrast/direction
  strata are not independent biological mechanisms.
- PCA is exploratory and does not establish causation.
- Separate contrasts do not establish a formal
  genotype-by-light-by-flight interaction.
- Flight-versus-ground associations do not isolate microgravity.

PROVENANCE AND DATA USE
See the corresponding notebook for source URLs, retrieval steps,
analysis logic, and execution history. Source dataset reuse terms
remain those specified by NASA OSDR; derived outputs do not
change or replace those terms. Raw FASTQ files are not included.

This archive supplements the research notebooks and proposal.
It is not a competition submission PDF.
