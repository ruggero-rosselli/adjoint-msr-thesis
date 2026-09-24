# Chapter 2 revision after Cyril's review

- Branch: `review/cyril-chapter2-20260924`.
- Reviewed manuscript: `2026-09-22_141919_full_ebf3d7b-source-clean`.
- Exact source baseline for latexdiff: `ebf3d7b`.
- Renamed feedback: `versions/feedback/2026-09-24_233009_full_feedback-cp.pdf`.
- [All 73 annotated passages](cyril_chapter2_20260924_annotations.md).

## Organisation

The revised sequence follows Cyril's accompanying message:

1. Reactor history, the lull in development, renewed CNRS/MSFR work and contemporary concepts; advantages and challenges of the selected fast-cavity family.
2. Published calculation models, with the fast-cavity comparison table at the end.
3. Sensitivity methods and reactor applications.
4. The model adopted here, with diffusion, laminar incompressible flow, buoyancy, precursor transport and benchmark feedback assumptions stated before the equations.
5. Chapter conclusion.

Short, unnumbered bold paragraph headings identify definitions, alternatives and modelling choices. Existing prose, equations and figures are retained where they remain useful. The aim is to implement this review, not to perform a wholesale stylistic rewrite.

## Annotation dispositions

| Comments | Changes |
| --- | --- |
| 1–2 | Introduce solid- and liquid-fuel salt systems in that order, with Kairos as the solid-fuel example and an aqueous-fuel footnote. |
| 3–6 | Add ARE/MSRE photographs; explicitly distinguish the unbuilt MSBR breeder from MSRE; quantify reference MSFR temperatures. |
| 7–8, 17–21 | Continue the history through competing reactor priorities and renewed CNRS/MSFR work; discuss ASTRID and contemporary French cavity concepts with qualified historical claims. |
| 9–16 | Give Saltfoss's moderator; replace the design table by elementary characteristics; clarify selection/grouping, Moltex's liquid fuel, and ARAMIS's actinide-use objective. |
| 22–24 | State the spatial-flow modelling need directly and use the requested fluid/coupling wording. |
| 25–31 | Make angular integration explicit; distinguish scalar flux from angular isotropy; define the neutron-diffusion superscript; write the normal derivative explicitly; explain equivalent cancellation of same-group scattering. |
| 32–34 | State the constant-reference-density/Boussinesq approximation; display constant-viscosity momentum balance; identify and display Stokes equations. |
| 35–42 | Remove unnecessary heat-sink wording; move buoyancy to the fluid subsection; explain unresolved turbulent fluxes; announce the laminar choice; justify density-only feedback through the benchmark; clarify fixed-temperature stationarity. |
| 43–48 | Group deterministic methods and Monte Carlo/precomputed approaches explicitly; add CNRS's Blanco example; classify the listed coupling strategies; move the cavity-only summary table to its own closing subsection. |
| 49–55 | Shorten the optimisation example; explain uncertainty propagation; group local and global methods coherently and state why this thesis uses local derivatives; clarify finite-difference step choice. |
| 56–64 | Add method headings; separate tangent and response equations; identify the adjoint source; state centred-FD accuracy and the intrusive derivative requirements. |
| 65–67 | Announce continuous/discrete alternatives and group their advantages/limitations; move the short automation discussion to the methods subsection. |
| 68–73 | Define the adjoint neutron problem, remove the unnecessary normalisation aside, state the circulating-fuel application of established theory, clarify what Jeong's paper leaves unspecified, and identify the sampled global studies. |

## Scientific qualifications retained

- The available sources support continuity of CNRS expertise and a shared fast-cavity architecture for MSFR, ARAMIS-P and Stellarium. They do not establish direct descent of every French industrial concept from the CNRS design. The text avoids that universal claim.
- The CEA annual report describes the end/postponement of the ASTRID demonstrator project and a broader research programme. It does not document a quantified transfer of funding to MSRs.
- Doppler feedback is omitted to match the simplified CNRS benchmark. Brovchenko et al. (2019), Tables 16–20, show that its contribution can be comparable to, or larger than, density feedback for some reference fuels; fast spectrum alone does not justify neglecting it.
- Cancellation of scattering in the monoenergetic scalar balance follows from integration over directions, not from isotropy of the angular flux.
- Statistical global sensitivity measures are not generally equivalent to finite differences. The revised text describes sampling and statistical measures without making that identification.
- The Jeong paper's handling of eigenvalue and power under perturbations remains unspecified in the displayed equations. The revision does not infer an implementation error or invent its missing constraint treatment.

## Source additions and provenance

- `Rosenthal2010ORNLReactors`: ORNL/TM-2009/181, revised March 2010; reactor history and historical photographs. [Figure provenance](../../figures/background/historical_msr_sources.md).
- `CEADEN2019Report`: CEA/DEN annual report for 2019, produced in October 2020 according to the original PDF metadata; page 14 for ASTRID and the research programme.
- `Seaborg2023FuelChoice`: developer announcement of 4 July 2023, for graphite moderation and the fuel choice.
- `Blanco2021Coupling`: PHYSOR 2020 poster published in EPJ Web of Conferences 247, 06013 (2021), DOI 10.1051/epjconf/202124706013. [Numerical-source checks](cyril_numerical_sources.md).

## Comparison scope

The main checkout already contained unrelated uncommitted changes enabling and extending the neutronics-spectrum appendix. Those files are preserved and excluded from the review commits. The latexdiff recipe is run from a clean detached worktree at the revision commit, against the exact sent-source commit, so those unrelated edits do not obscure the Chapter 2 comparison. The new chapter order causes moved blocks to appear as deletions and additions in latexdiff.


## Build and review checks

- `make pdf` completed successfully in the main checkout. The final LaTeX log has no undefined citations or references; the remaining overfull boxes are outside Chapter 2.
- Rendered and inspected the historical photographs, contemporary-design table and fast-cavity-model table (PDF pages 17, 20 and 27 of the revised main checkout build).
- `make supervisor-check` validated all 17 manifest entries and their PDF checksums.
- SHA-256 checks confirm that the pre-existing edits to `main.tex` and `appendices/adjoint_freefem/neutronics_spectrum.tex` remain unchanged.
- Manuscript revision commit: `f527611`. Later commits in this review branch may record documentation without changing the manuscript.

The ordinary latexdiff invocation encountered invalid markup at the changed `tabularx` column specification (`Misplaced \noalign`). For this comparison, a temporary executable wrapper adds `--add-to-config "PICTUREENV=tabularx"` to `latexdiff`; the existing `make latexdiff BASE=ebf3d7b` recipe is otherwise unchanged. Tables are displayed as whole blocks, rather than mixing deleted and added cells with incompatible column layouts. The wrapper is `build/cyril-review/latexdiff-tables.sh`; the log is `build/cyril-review/latexdiff-build.log`.


The table-safe latexdiff completed successfully (179 pages); representative table and model-introduction pages were rendered and inspected. The PDF is copied to `main-diffebf3d7b.pdf` at the repository root. The diff has a duplicate PDF destination warning from reordered sections and some markup-related layout warnings; the ordinary manuscript build does not have undefined references or citations. The reordering means some moved prose is marked as large deletions/additions rather than recognised as a move.

To reproduce the comparison from the retained clean worktree:

```sh
cd build/cyril-review/diff-checkout
make latexdiff BASE=ebf3d7b LATEXDIFF="$(pwd)/../latexdiff-tables.sh"
```
