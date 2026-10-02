# Introduction and conclusions drafting archive

The original English drafts below were prepared on 25 September 2026. They are
preserved as a drafting archive; they are not the active manuscript sources.

## Active integration

Branch `work/introduction-conclusions-20261002` starts from `master` at
`74ba66f`. The first integration uses:

- [Introduction](../../chapters/introduction/main.tex), included as Chapter 1.
- [Conclusions and perspectives](../../chapters/conclusions/main.tex), included as Chapter 7.
- [Full manuscript](../../main.pdf), rebuilt with `make pdf`.

Edit the chapter sources above for further manuscript work. The initial pass
puts the sensitivity rationale and multiphysics objective first, treats solver
splitting as an implementation choice, and gives priority to other responses
(including power peaking and maximum temperature), optimisation and uncertainty
propagation. It removes the older generic perturbation/mesh-study and industrial
scalability programme. A focused comparison with a discrete adjoint remains.

This is a working integration, not a final scientific sign-off. Further editorial
work should review overlap with Chapter 2 and the balance of the concluding
perspectives. Numerical reconciliation of the corrected 1D sensitivities remains
separate from this integration; no new solver runs or corrected error figures
have been introduced. The original numerical notes below record the earlier
manuscript state and should be checked against the active results chapters.

The integrated manuscript builds with the canonical PDF command. Chapter labels
resolve to 1–7, all citations and cross-references resolve, and the new chapter
openings and contents page have been inspected. Existing layout warnings outside
these chapters remain; the integration does not change their sources.

## Original drafts

- [introduction.tex](introduction.tex): proposed Chapter 1.
- [conclusions_perspectives.tex](conclusions_perspectives.tex): proposed Chapter 7.
- [PDF preview](../../build/framing/thesis_framing_preview.pdf): both chapters,
  followed by their cited references.
- [thesis_framing_preview.tex](thesis_framing_preview.tex): standalone preview root.

The introduction develops the research question from reactor design and
circulating-fuel couplings, then defines the response and operating constraints,
positions the continuous adjoint method, and states the demonstrated scope.
The conclusion draws together the findings by scientific question. Perspectives
proceed from resolving the remaining numerical issues to broader responses,
geometry, scalable implementation, model fidelity, uncertainty and transients.

The two drafts use the manuscript's existing notation, citation keys and chapter
labels. No new bibliographic entries are introduced. The preview imports labels
from the existing main build and numbers the proposed chapters 1 and 7.

## Build the preview

Run from the repository root, with an existing `build/latex/main.aux`:

```sh
latexmk -pdf -interaction=nonstopmode -file-line-error -halt-on-error \
  -outdir=build/framing drafts/framing/thesis_framing_preview.tex
```

If the main auxiliary file is absent or the chapter structure has changed, refresh
it using the normal `make pdf` workflow first. Generated preview files stay in
the ignored `build/framing/` directory.

## Numerical points to reconcile before final integration

These are editorial checks, rather than additional thesis results. No solver
calculations were rerun while preparing these drafts.

1. **The corrected 1D diffusion derivative.** Chapter 4 still tabulates a 1.50%
   discrepancy for the temperature-feedback coefficient in
   [sens_various.tex](../../chapters/msr1D/tables/sens_various.tex).
   [Chapter 6's results](../../chapters/adjoint_freefem/sections/results.tex)
   attribute the earlier discrepancy to harmonic face averaging and state that
   correcting its derivative makes the discrepancy negligible. The draft
   conclusion does not claim a new corrected numerical comparison. The final
   manuscript should present a consistent, reproducible comparison from the
   corrected implementation and update the associated discussion.

2. **The adjoint eigenvalue comparison.**
   [The FreeFEM implementation section](../../chapters/adjoint_freefem/sections/implementation.tex)
   says the initial direct and adjoint eigenvalues agree to solver tolerance.
   [The spectral appendix](../../appendices/adjoint_freefem/neutronics_spectrum.tex)
   reports a larger difference associated with separately stabilising the
   continuous precursor adjoint. The wording should be aligned. The draft does
   not use eigenvalue coincidence as an exact numerical verification claim.

3. **Boundary and weak-sensitivity discrepancies.** The lid-velocity corner
   explanation remains plausible rather than conclusive. The delayed-neutron
   fraction outliers also remain open. The original draft proposed a broader test programme; the integrated
   chapter retains a focused comparison with the complete discrete adjoint.

## Evidence used for the synthesis

| Claim or boundary | Current manuscript source |
| --- | --- |
| Prescribed power, variable multiplication factor, and physical interpretation | [Background criticality formulation](../../chapters/background/sections/reactor_physics/criticality.tex) |
| Prior coupled criticality and circulating-fuel adjoints; no priority claim | [Reactor applications review](../../chapters/background/sections/sensitivity/reactor_applications.tex), [existing full-text source notes](../literature_review/section24_sources.md) |
| 1D adjoint compatibility, normalisation and interface displacement | [Lagrangian formulation](../../chapters/msr1D/sections/lagrangian.tex), [numerical application](../../chapters/msr1D/sections/numerical.tex) |
| Direct-model discrepancies of at most 0.37% for temperature profiles and 3.2 pcm relative to CEA diffusion | [Benchmark results and assessment](../../chapters/benchmark_cnrs/sections/results.tex) |
| Partitioned adjoint and omitted SUPG parameter derivatives | [Adjoint implementation](../../chapters/adjoint_freefem/sections/implementation.tex) |
| 103 sensitivities and maximum 0.0582% discrepancy for the stated neutronics operator data | [Adjoint results](../../chapters/adjoint_freefem/sections/results.tex) |
| Demonstrated 2D laminar cavity, density-only feedback and local heat deposition | [Spatial model assumptions](../../chapters/benchmark_cnrs/sections/model.tex), [benchmark definition](../../chapters/benchmark_cnrs/sections/benchmark.tex) |

The 103-versus-one comparison counts additional solves for one response; it is
not a measured 103-fold speedup. The direct comparisons are numerical verification,
not experimental validation. The general mathematical framework and its possible
applications are distinguished from the coupled reactivity calculations actually
demonstrated.

## Chapter integration

`main.tex` now includes the active introduction before Chapter 2 and the active
conclusions after Chapter 6, before the appendices. The artificial chapter-counter
increment has been removed; Chapters 2–6 keep their existing numbers. The unused
instructional placeholders `chapters/01_introduction.tex` and
`chapters/06_conclusion.tex` have been retired in favour of the descriptive chapter
paths above.

## Draft checks

The standalone preview compiled successfully with all citations and cross-references
resolved and no overfull boxes. Representative introduction, results and perspectives
pages were visually inspected. The preview contains four introduction pages, five
conclusions/perspectives pages and one references page. Numerical claims were checked
against the current manuscript; these checks did not rerun the research solvers.
