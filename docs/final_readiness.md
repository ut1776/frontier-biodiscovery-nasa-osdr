# Final Readiness and Handoff

**Repository:** [Frontier BioDiscovery](https://github.com/ut1776/frontier-biodiscovery-nasa-osdr)  
**Default branch:** `main`  
**Scope:** DrivenData — Data to Discovery: Advancing Space Crops & Astronaut Health

This checklist separates what is present in the public repository from work that cannot honestly be marked complete yet. A green structural CI check is not scientific validation or proof of competition submission.

## Repository and documentation

- [x] Separate Space Crops and Precision Health research tracks.
- [x] Official DrivenData competition and NASA OSDR links.
- [x] Plain-language quickstart and links to NASA OSDR tutorials.
- [x] Conceptual animated SVGs for both tracks, clearly labeled as illustrations.
- [x] Space Crops gallery explicitly labels its figures as OSD-678 supporting-pilot outputs, not OSD-971 results.
- [x] Precision Health pilot figures and aggregate evidence tables are published with caveats.
- [x] NASA/DrivenData relationship is described without implying team affiliation or endorsement.
- [x] GitHub Actions structural checks cover required repository paths, figure assets, remote/local README image links, notebooks, derived CSVs, SVG XML, and PDF signatures for any proposal PDFs committed under `submission/`.
- [x] Remove obsolete merged branches. Live GitHub verification confirms that `main` is the only remaining branch.

## Space Crops — scientific completion gates

- [x] Primary dataset identified: OSD-971 / GLDS-791.
- [x] Separate supporting pilot identified: OSD-678 / GLDS-612.
- [x] OSD-971 sample and assay inventory validation documented.
- [ ] Retrieve and version the primary OSD-971 raw-count matrix and annotation resources.
- [ ] Reconcile the final sample/design metadata and preserve a machine-readable provenance record.
- [ ] Audit model estimability, replication, dispersion, and statistical power.
- [ ] Run the prespecified genotype-by-flight-by-tissue analysis where estimable; otherwise narrow the question and label it exploratory.
- [ ] Publish model diagnostics, effect sizes, uncertainty, FDR procedure, software versions, and reproducible outputs.
- [ ] Verify the incremental contribution against the original OSD-971 publication.

**Current interpretation:** the OSD-971 hypothesis is proposed, not confirmed. OSD-678 results are workflow-development evidence only and are not independent validation of OSD-971.

## Precision Health — scientific completion gates

- [x] Primary dataset identified: OSD-316 / GLDS-316 / PRJNA627324.
- [x] Deterministic pilot documented: 2,000 reads per 33 runs (66,000 total), IgBLAST 1.22.0, OGRDB human IGH reference release 10.
- [x] Aggregate assignment and productivity-parse counts published with caveats.
- [x] Aggregate working-audit counts documented: 33/33 run-to-sample, participant, and group agreement.
- [ ] Publish the actual row-level ENA-to-OSDR crosswalk with source accessions, documented mapping rules, and a validation log. Do not synthesize missing rows or identifiers.
- [ ] Independently rerun the crosswalk from source records and reproduce all reported aggregate counts.
- [ ] Resolve IgM-specific orientation, junction, frame, stop-codon, and productivity-field semantics. The 60,252 UNCLASSIFIED records are a technical parsing limitation, not evidence of biological nonproductivity.
- [ ] Process full available read depth with pinned tools/references and documented quality filters.
- [ ] Prespecify clonotype persistence, turnover, overlap, diversity, and baseline-relative recovery endpoints.
- [ ] Publish participant-level analysis only after identity/timepoint mappings and annotation logic are reproducible; include sensitivity analyses and small-cohort limitations.

**Current interpretation:** the 66,000-read pilot is not a full-depth analysis. Participant-level trajectories, clinical biomarkers, causal effects, and population-level conclusions are not established.

## Competition submission gates

- [x] Recheck the current official rules, proposal format, eligibility, and deadline on the [DrivenData competition page](https://www.drivendata.org/competitions/314/data-to-discovery-propose/). The current Phase 1 format is one PDF per track: proposed research (up to 3 pages), Phase 2 plan (up to 1 page), AI-use statement (up to 1 page), and references (no page limit); US Letter or A4, margins at least 1 inch, font at least 11 point, single spacing or greater. Final deadline: February 23, 2027, 11:59 p.m. UTC.
- [ ] Verify the final Space Crops proposal PDF locally against the current source and required page/format rules.
- [ ] Verify the final Precision Health proposal PDF locally against the current source and required page/format rules.
- [ ] Upload each PDF to its matching track in the official competition platform.
- [ ] Confirm the platform shows a successful submission/receipt for each track and retain the confirmation.
- [ ] Ensure AI-use disclosures and references match the final submitted documents.

**Submission status:** no upload or receipt is verified by this repository. Do not describe either proposal as submitted until the competition platform confirms it.

## What CI does and does not mean

The GitHub Actions workflow checks repository structure, required figure assets, remote and local README image links, notebook JSON shape, CSV syntax/column consistency, SVG XML, and PDF signatures for any proposal PDFs committed under `submission/`. The proposal PDFs are currently kept in private working storage and are therefore not inspected by public-repository CI. The workflow does not execute notebooks, download NASA data, rerun bioinformatics, assess statistical validity, independently reproduce the crosswalk, or interact with DrivenData.

## Official references

- [DrivenData — Data to Discovery](https://www.drivendata.org/competitions/314/data-to-discovery-propose/)
- [NASA OSDR](https://osdr.nasa.gov/)
- [OSD-971 / GLDS-791](https://osdr.nasa.gov/bio/repo/data/studies/OSD-971)
- [OSD-678 / GLDS-612](https://osdr.nasa.gov/bio/repo/data/studies/OSD-678)
- [OSD-316 / GLDS-316](https://osdr.nasa.gov/bio/repo/data/studies/OSD-316)
- [NASA OSDR Tutorials](https://osdr-tutorials.readthedocs.io/en/latest/)
