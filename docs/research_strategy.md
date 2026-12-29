# Research Strategy

## Project scope

Frontier BioDiscovery maintains two distinct proposal tracks for DrivenData's *Data to Discovery: Advancing Space Crops & Astronaut Health*: **Space Crops** and **Precision Health**. They have separate scientific questions, primary datasets, analyses, evidence ledgers, and competition submissions. Results are not pooled across tracks.

- [Space Crops track](../space_crops/README.md): Arabidopsis transcriptional responses associated with spaceflight.
- [Precision Health track](../precision_health/README.md): participant-resolved IgM antibody-repertoire dynamics during long-duration spaceflight.

## Space Crops — primary research question

**Question:** Do Arabidopsis genotypes differing in polyamine-pathway biology show different root-versus-shoot transcriptional responses associated with spaceflight, relative to the Col-0 reference genotype?

Primary study: **OSD-971 / GLDS-791**. The study contains 72 RNA-seq samples: 36 flight and 36 ground-control samples, split between root and shoot tissues and six genotype labels. The documented design has three biological samples per genotype within each flight-by-tissue group. The two *cuao3* knockdown labels are retained as distinct genotypes rather than merged.

The planned genotype-specific tissue contrast is:

\[
D_g = LFC_{g,root} - LFC_{g,shoot}
\]

and the primary difference relative to Col-0 is:

\[
\Delta_g = D_g - D_{Col-0}.
\]

This targets the genotype-by-flight-by-tissue interaction. The model plan is a negative-binomial RNA-seq analysis with flight, tissue, genotype, and estimable interactions; effect sizes and uncertainty; model diagnostics; and false-discovery-rate control. Batch terms will be included only when supported by the design and estimable. If the full interaction cannot be estimated reliably, the analysis will be narrowed and reported as exploratory rather than overstated.

**Current evidence status:** Notebook 02 validates the OSD-971 sample inventory, group structure, API/ISA metadata correspondence, assay records, and sequencing-file inventory. The full OSD-971 raw-count differential-expression interaction analysis has not yet been completed in this repository. The hypothesis is proposed, not confirmed.

## Space Crops — separate supporting pilot

**OSD-678 / GLDS-612** is a separate 36-sample Arabidopsis leaf RNA-seq study with flight/ground, genotype, and light conditions. Notebook 03 analyzes NASA-provided processed expression and differential-expression resources and performs downstream summaries, directional Gene Ontology (GO) analysis, gene-recurrence analysis, PCA, and figure generation.

The pilot supports workflow development only. It is not pooled with OSD-971, does not establish the OSD-971 interaction, and is not independent validation of the polyamine-pathway hypothesis. GO terms are hierarchical and overlapping; counts of significant terms must not be interpreted as counts of independent mechanisms. PCA is descriptive, not causal evidence.

## Precision Health — separate research question

**Question:** How do individual IgM antibody repertoires change across preflight, in-flight, and postflight sampling, and which repertoire features distinguish shared responses from participant-specific trajectories?

Primary study: **OSD-316 / GLDS-316 / PRJNA627324**. The proposal focuses on participant-resolved temporal patterns in clonotype persistence and turnover and baseline-relative postflight recovery. It acknowledges the original OSD-316 publication and does not claim first discovery of spaceflight-associated repertoire changes.

The pilot sampled 2,000 reads from each of 33 runs (66,000 total), using IgBLAST 1.22.0 and OGRDB human IGH reference release 10. Aggregate V/D/J assignment rates and the productivity-field parsing limitation are documented in the [Precision Health evidence package](../outputs/precision_health/README.md). A subsequent working-analysis audit reported 33/33 run-to-sample matches and 33/33 participant- and group-label agreements. These are aggregate counts only: the row-level crosswalk and validation log are not yet in the public repository, so independent reproduction remains outstanding. The large UNCLASSIFIED productivity category is a technical parsing/annotation limitation, not a biological nonproductivity result.

The cohort comprises five cosmonauts and four ground controls. Small sample size, sampling-schedule differences, read subsampling, annotation uncertainty, and non-detection must constrain interpretation. No participant-level trajectory, clinical biomarker, causal effect, or population-level conclusion is claimed as established by the pilot.

## Shared analytical safeguards

1. Preserve original study, accession, assay, sample, participant, and run identifiers.
2. Keep the two research tracks and their source datasets separate.
3. Verify experimental design, mapping, and group sizes before longitudinal or interaction analyses.
4. Distinguish completed validation and exploratory pilots from planned confirmatory analyses.
5. Report effect sizes, uncertainty, multiple-testing procedures, software/reference versions, and model diagnostics.
6. Treat unresolved metadata or annotation issues as limitations; do not infer missing mappings or biological classifications.
7. Do not infer that flight-versus-ground contrasts isolate microgravity; other mission-associated factors may differ.
8. Avoid translating molecular associations directly into crop yield, nutritional quality, clinical biomarkers, or mission-readiness claims without appropriate measurements and validation.

## Phase 2 priorities

### Space Crops
1. Retrieve and document OSD-971 count data and annotation resources.
2. Reconcile sample identifiers and design covariates against validated metadata.
3. Audit estimability, replication, dispersion, and power before selecting the final model.
4. Fit the planned interaction where justified; otherwise document a narrower estimable analysis.
5. Perform pathway analysis with versioned annotations and an explicit gene universe.
6. Compare planned estimands with the published OSD-971 analysis to define incremental contribution accurately.

### Precision Health
1. Publish the row-level crosswalk and validation log underlying the reported 33/33 aggregate audit, then independently rerun it.
2. Complete full-depth read processing with version-pinned tools and references.
3. Resolve IgM-specific orientation, junction, frame, stop-codon, and productivity handling before biological interpretation.
4. Prespecify clonotype persistence, turnover, overlap, diversity, and baseline-relative recovery endpoints.
5. Separate participant-level trajectories from group-level descriptive summaries and perform sensitivity analyses.

Both tracks will publish code, permitted derived outputs, figures, and provenance where data-use terms allow. A manuscript will be prepared only if the completed analyses support a defensible contribution.

## Dataset attribution

Cite NASA OSDR accessions and associated publications according to OSDR guidance. Space Crops primary study: OSD-971 / GLDS-791, DOI [10.26030/j57a-7q73](https://doi.org/10.26030/j57a-7q73). Precision Health primary study: OSD-316 / GLDS-316 / PRJNA627324, DOI [10.26030/52jr-2e46](https://doi.org/10.26030/52jr-2e46). Verify source-record metadata and DOI resolution before publication.
