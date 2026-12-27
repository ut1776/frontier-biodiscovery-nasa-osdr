# Research Strategy

## Scope

The current Frontier BioDiscovery competition project is focused on the **Space Crops** track of DrivenData's *Data to Discovery: Advancing Space Crops & Astronaut Health*. It is built around one primary study and one separate supporting pilot. The repository does not currently contain a completed Precision Health proposal.

## Primary research question — OSD-971 / GLDS-791

**Question:** Do Arabidopsis genotypes differing in polyamine-pathway biology show different root-versus-shoot transcriptional responses associated with spaceflight, relative to the Col-0 reference genotype?

OSD-971 contains 72 RNA-seq samples: 36 flight and 36 ground-control samples, split between root and shoot tissues and six genotype labels. The documented design has three biological samples per genotype within each flight-by-tissue group. The two cuao3 knockdown labels are retained as distinct genotypes rather than merged.

The planned genotype-specific tissue contrast is:

\[
D_g = LFC_{g,root} - LFC_{g,shoot}
\]

and the primary difference relative to Col-0 is:

\[
\Delta_g = D_g - D_{Col-0}.
\]

This targets the genotype-by-flight-by-tissue interaction. The model plan is a negative-binomial RNA-seq analysis with flight, tissue, genotype, and estimable interactions; effect sizes and uncertainty; model diagnostics; and false-discovery-rate control. Batch terms will be included only when supported by the design and estimable. If the full interaction cannot be estimated reliably, the analysis will be narrowed and reported as exploratory rather than overstated.

**Current evidence status:** Notebook 02 validates the OSD-971 sample inventory, group structure, API/ISA metadata correspondence, assay records, and sequencing-file inventory. The full OSD-971 raw-count differential-expression interaction analysis has not yet been completed in this repository. The hypothesis is therefore proposed, not confirmed.

## Supporting pilot — OSD-678 / GLDS-612

OSD-678 is a separate Arabidopsis leaf RNA-seq study with 36 samples across flight/ground, genotype, and light conditions. Notebook 03 analyzes NASA-provided processed expression and differential-expression resources and performs downstream summaries, directional Gene Ontology (GO) analysis, gene-recurrence analysis, PCA, and figure generation.

The pilot provides experience with the OSDR data structure and exploratory analytical workflow. It is not pooled with OSD-971, does not establish the OSD-971 interaction, and is not independent validation of the polyamine-pathway hypothesis. GO terms are hierarchical and overlapping; counts of significant terms must not be interpreted as counts of independent mechanisms. PCA is descriptive, not causal evidence.

## Analytical safeguards

1. Preserve the original study, accession, assay, sample, and contrast identifiers.
2. Keep separate experiments separate unless a defensible harmonization strategy is established.
3. Verify the experimental design and group sizes before fitting models.
4. Use a clearly defined tested-gene universe for enrichment analyses.
5. Report effect sizes, uncertainty, multiple-testing procedures, and model diagnostics.
6. Distinguish confirmatory analyses from exploratory analyses and hypotheses.
7. Do not infer that flight-versus-ground contrasts isolate microgravity; other mission-associated factors may differ.
8. Avoid translating model-plant molecular associations directly into crop yield, nutritional quality, or mission-readiness claims without appropriate measurements and validation.

## Phase 2 priorities

1. Retrieve and document the OSD-971 count data and relevant annotation resources.
2. Reconcile sample identifiers and design covariates against the validated metadata.
3. Audit estimability, replication, dispersion, and power before selecting the final model.
4. Fit the planned interaction model where justified; otherwise document a narrower estimable analysis.
5. Perform pathway-level analysis with versioned annotations and an explicit gene universe.
6. Compare the planned estimands with the published OSD-971 analysis to define the incremental contribution accurately.
7. Publish reproducible code, permitted derived data, and complete provenance; prepare a manuscript only if the results support a defensible contribution.

## Dataset attribution

Cite NASA OSDR accessions and associated publications according to OSDR guidance. Primary study: OSD-971 / GLDS-791, DOI [10.26030/j57a-7q73](https://doi.org/10.26030/j57a-7q73). Associated publication: [10.1038/s41526-026-00663-4](https://doi.org/10.1038/s41526-026-00663-4) (verify DOI link in the source record before publication).
