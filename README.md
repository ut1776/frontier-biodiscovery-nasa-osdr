# Frontier BioDiscovery

**NASA OSDR research | DrivenData: Data to Discovery — Space Crops**

Frontier BioDiscovery is an independent, reproducible research project examining plant molecular responses associated with spaceflight. The current competition proposal focuses on the **Space Crops** track.

The project uses two distinct NASA Open Science Data Repository (OSDR) studies for different purposes:

- **Primary study — OSD-971 / GLDS-791:** Arabidopsis RNA-seq from spaceflight and matched ground-control conditions, with root and shoot tissues and six genotype labels. This study is the basis of the proposed genotype-by-flight-by-tissue research question.
- **Supporting pilot — OSD-678 / GLDS-612:** a separate Arabidopsis leaf RNA-seq study spanning flight/ground, genotype, and light conditions. Its processed data are used for exploratory downstream analyses. It is not pooled with OSD-971 and does not independently validate the proposed polyamine-pathway hypothesis.

## Research question

Do plant genotypes differing in polyamine-pathway biology show different root-versus-shoot transcriptional responses associated with spaceflight, relative to Col-0?

The planned primary contrast is a genotype difference in the root-versus-shoot flight effect:

$$
D_g = \\mathrm{LFC}_{g,\\mathrm{root}} - \\mathrm{LFC}_{g,\\mathrm{shoot}},
\\qquad
\\Delta_g = D_g - D_{\\mathrm{Col\\text{-}0}}.
$$

This is a planned analysis, not a completed result. The current repository validates OSD-971 sample and assay metadata; it does **not** yet report a completed raw-count differential-expression interaction model for OSD-971.

## Research progress

| Component | Current status |
|---|---|
| OSDR study discovery | Notebook 01 executed |
| OSD-971 sample/assay validation | 72 sample records checked; balanced design and metadata cross-checks documented in Notebook 02 |
| OSD-678 supporting pilot | Notebook 03 executed; downstream analyses and derived outputs committed |
| OSD-971 primary interaction analysis | Planned; not yet completed |
| Precision Health track | Not developed as a competition submission |

### Notebooks

1. [OSDR study discovery](notebooks/01-osdr-research-dataset-discovery.ipynb) — API-based study discovery and metadata exploration.
2. [OSD-971 validation](notebooks/02-osd971-validation.ipynb) — sample, assay, experimental-design, and sequencing-inventory validation for the primary study.
3. [OSD-678 supporting pilot](notebooks/03-osd678-validation.ipynb) — downstream analysis of NASA-provided processed expression and differential-expression data, including directional GO analyses, gene recurrence summaries, PCA, and figures.

### Derived outputs

- [Tables](outputs/tables/) — derived CSV files and their descriptions.
- [Figures](outputs/figures/) — generated exploratory and design figures.
- [Output archive notes](outputs/README.txt) — provenance and interpretation notes.
- [Output file manifest](outputs/file_manifest.json) — inventory of files actually committed under `outputs/` (excluding the manifest itself).

## Reproducibility

The notebooks are designed for Jupyter-compatible environments, including hosted notebook services. Install the Python dependencies with:

```bash
python -m pip install -r requirements.txt
```

The notebooks may retrieve public metadata and source files from NASA OSDR. Re-running them may require network access and can produce outputs that differ if upstream records or annotations change. Record the retrieval date and preserve the source accession and file provenance when reproducing an analysis.

## Scientific interpretation and limitations

- OSD-971 and OSD-678 are separate experiments and are not combined as if they were one cohort.
- The OSD-678 notebook analyzes NASA-provided processed expression/differential-expression resources; it is not an independent raw-FASTQ reproduction of those differential-expression results.
- The 611 significant directional GO associations reported by the pilot are overlapping, hierarchical terms across multiple contrast/direction strata—not 611 independent biological mechanisms.
- PCA is exploratory and descriptive; it does not establish causation.
- Flight-versus-ground comparisons cannot isolate microgravity from other spaceflight-associated factors.
- The OSD-971 polyamine-pathway interaction hypothesis remains to be tested. No causal, crop-yield, nutritional-quality, or operational-performance claim is made.
- Model-organism results should not be presented as direct evidence of human outcomes.

## Data, attribution, and responsible use

NASA OSDR is the source of the biological study records and source data. Cite each accession and its associated publication according to OSDR guidance. Respect the reuse terms attached to each source dataset; this repository's code and derived materials do not change the license of NASA source data.

Do not commit raw FASTQ files, restricted data, credentials, or private competition materials. Derived files should retain clear provenance to their source study and generating notebook. AI assistance used in preparing competition materials is disclosed in the proposal's AI use statement.

## Competition and references

- [DrivenData — Data to Discovery](https://www.drivendata.org/competitions/314/data-to-discovery-propose/page/996/)
- [NASA Open Science Data Repository](https://osdr.nasa.gov/)
- [OSDR Biological Data API](https://visualization.osdr.nasa.gov/biodata/api/)
- OSD-971 / GLDS-791 dataset DOI: [10.26030/j57a-7q73](https://doi.org/10.26030/j57a-7q73)
- OSD-971 associated publication: [10.1038/s41526-026-00663-4](https://doi.org/10.1038/s41526-026-00663-4)

## Current competition scope

The active proposal and research plan in this repository are for **Space Crops only**. The `precision_health/` directory is retained as an explicitly unstarted placeholder, not as a second completed proposal. The final proposal PDF is maintained separately for submission through DrivenData; this repository does not claim that a competition upload has occurred.
