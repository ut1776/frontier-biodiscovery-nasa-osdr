# Space Crops — Research Track

**Frontier BioDiscovery | DrivenData: Data to Discovery — Space Crops**

Space Crops is one of two separately maintained Frontier BioDiscovery research tracks. Its proposal, datasets, notebooks, and evidence remain distinct from the Precision Health track.

## Primary study

**OSD-971 / GLDS-791** — Arabidopsis RNA-seq from flight and ground-control conditions, with root and shoot tissues and six genotype labels. The research question tests whether genotypes differing in polyamine-pathway biology show different root-versus-shoot transcriptional responses associated with spaceflight, relative to Col-0.

## Separate supporting pilot

**OSD-678 / GLDS-612** — a separate 36-sample Arabidopsis leaf RNA-seq study spanning flight/ground, genotype, and light conditions. It supports exploratory workflow development only; it is not pooled with OSD-971 or treated as validation of the primary hypothesis.

## Evidence and status

- OSD-971 sample and assay metadata validation is documented in [Notebook 02](../notebooks/02-osd971-validation.ipynb).
- The full primary OSD-971 raw-count differential-expression interaction analysis remains planned; the hypothesis is not presented as confirmed.
- OSD-678 pilot outputs are documented in [Notebook 03](../notebooks/03-osd678-validation.ipynb).
- The proposal and submission are separate from Precision Health. Proposal PDFs and submission-only materials remain in private working storage; this repository does not claim that the proposal has been uploaded to DrivenData.

## Interpretation safeguards

The OSD-678 pilot is not independent validation of the OSD-971 hypothesis. GO terms are hierarchical and overlapping; PCA is descriptive, not causal evidence. Flight-versus-ground comparisons do not isolate microgravity from other mission-associated exposures. Molecular associations will not be translated directly into crop yield, nutritional quality, or mission-readiness claims without appropriate measurements and validation.

See the [project-wide research strategy](../docs/research_strategy.md) and [root README](../README.md) for the two-track overview.
