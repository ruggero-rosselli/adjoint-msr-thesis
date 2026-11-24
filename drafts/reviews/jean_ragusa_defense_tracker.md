# Jean Ragusa review: defense preparation tracker

Created: 2026-11-16. Last updated: 2026-11-24.

Purpose: track preparation to answer Jean's report and email, including manuscript corrections and optional additional calculations. Completion means having an adequate defense answer; implementing every suggested extension is not required.

Original feedback archive: `versions/reviewers/` (excluded from Git under the existing archive policy). The tracked inventory `drafts/reviews/reviewer_feedback_archive.tsv` records source information, document/receipt dates and SHA-256 checksums. Both reports are also indexed in `versions/manifest.tsv`. The archive contains Jean's and Adrien's original PDFs, Jean's original correction email, and searchable text copies. This tracker currently covers Jean's feedback; Adrien's discussion points have not yet been added to the task ranking.

Importance: 5 essential, 4 high, 3 useful, 2 secondary, 1 optional before the defense. Complexity: 1 straightforward to 5 substantial development. Time estimates are provisional working time, assuming reproducible solvers; runtime is additional where indicated. Origin describes the idea's attribution, not who will perform the work. Both includes suggestions that Jean makes more specific than the thesis. IDs remain stable when priorities change.

Sources: Jean's five-page report dated 2026-11-10, received 2026-11-15; his Gmail email of 2026-11-15, subject "RE: Manuscrit de thèse, Ruggero Rosselli"; comparison with the complete thesis and its active LaTeX sources. The detailed attribution comparison is in the accompanying conversation. Page references below use printed thesis page numbers.

| ID | Task / defense preparation | Origin | Importance /5 | Complexity /5 | Estimated time | Concrete outcome | Status |
|---:|---|---|:---:|:---:|---|---|---|
| 1 | Check kernel notation in Lemma 3.29. | Jean | 5 | 1 | 30 min–2 h | Confirm the correct operator, correct the typo, explain the solvability argument. | Done: checked and corrected in LaTeX, 2026-11-16; PDF rebuild pending. |
| 2 | Examine Jean's parameter-by-parameter SUPG explanation. | Both: your identified omissions; his discrepancy-pattern interpretation | 5 | 3 | ½–1 day | Map parameters to stabilization terms; distinguish hypotheses from established causes. | Pending |
| 3 | Test explicit SUPG parameter derivatives in sensitivity integrals. | Jean's specific test, building on your observation | 5 | 4 | 1–3 days | Compare corrected and existing sensitivities for representative outliers and well-agreeing controls. | Pending |
| 4 | Study finite-difference step size for selected weak 2D sensitivities and delayed-neutron fractions. | Both: your general procedure and 1D practice; his 2D extension | 5 | 3 | ½–2 days, plus runtime | Identify stable derivative estimates; distinguish FD uncertainty from adjoint discrepancies. | Pending |
| 5 | Prepare explanation of lid-velocity discrepancy. | Your observation, reiterated by Jean | 5 | 2 | 2–4 h | Present existing three-mesh uncoupled tests, corner issue and limits of the diagnosis. | Pending |
| 6 | Compare full and frozen-velocity sensitivities. | Jean | 4 | 4 | 1–3 days | Quantify the contribution of differentiating flow for informative parameters. | Pending |
| 7 | Reconsider supercritical admissible-core wording in Example 3.1. | Jean | 4 | 2 | 1–2 h | Correct or qualify the example; distinguish illustrative design constraints from the studied operating-state family. | Done: approved wording applied in LaTeX, 2026-11-20; PDF rebuild pending. |
| 8 | Assess explanation for close 1D agreement. | Jean's explanation; your fixed-mesh qualification | 4 | 3 | ½–1 day | Check transpose relationships and effects of coefficients, interfaces and gradient reconstruction. | Pending |
| 9 | Explain strong/weak constraint enforcement after discretization. | Jean, connecting existing thesis material | 4 | 3 | ½–1 day | Relate continuous equivalence, boundary multipliers, penalization and implemented boundary sensitivity. | Pending |
| 10 | Limited mesh-refinement study of coupled benchmark reactivity changes. | Jean | 3 | 3 | ½–1 day setup, plus runtime | Convergence evidence for representative benchmark states; distinguish from existing uncoupled sensitivity refinement. | Pending |
| 11 | Prepare mathematical-assumptions answer. | Both | 3 | 2 | 2–4 h | State differentiability, regularity, spectral assumptions and absence of a general coupled-adjoint existence/uniqueness proof. | Pending |
| 12 | Prepare scope and verification answer. | Both | 3 | 1 | 1–2 h | Explain what the laminar stationary cavity and 1D geometry tests establish and what further evidence is needed. | Pending |
| 13 | Evaluate reaction- and group-specific temperature coefficients. | Both: your observed dependence; his sensitivity demonstration | 3 | 3 | ½–2 days if existing OpenMC results suffice | Explain averaging; assess an economical demonstration of additional sensitivities. | Pending |
| 14 | Prepare a short uncertainty-propagation example. | Both: your perspective; his worked-example request | 3 | 3–4 | ½–2 days if suitable covariance data exist | Illustrate use of sensitivities with defensible uncertainties and correlations. | Pending |
| 15 | Position a state-dependent response as the next extension. | Both, already explicit in your perspectives | 3 | 2 explanation; 5 implementation | 2–4 h preparation; several days or more implementation | Explain smoothed maximum-temperature sources and scalar conditions; numerical demonstration is separate. | Pending |
| 16 | Correct duplicated phrases and "undistinguishable". | Jean | 2 | 1 | 30 min | Fix "First, we first…", "Equations eqs." and "indistinguishable"; check similar occurrences. | Pending |
| 17 | Make British/American spelling consistent. | Jean | 2 | 1–2 | 1–3 h | Apply one convention, preserving titles and quotations where appropriate. | Done: standardised manuscript prose to British English, 2026-11-24. |
| 18 | Prepare overview of automated/discrete-adjoint frameworks. | Jean's request for broader coverage | 2 | 2 | ½–1 day | Relate these approaches to the continuous, partitioned formulation and intended use. | Pending |
| 19 | Understand connection to goal-oriented error estimation. | Jean | 2 | 3 | ½–1 day | Distinguish response discretization-error estimation from parameter-derivative implementation verification. | Pending |
| 20 | Plan release of FreeFEM adjoint solver. | Jean | 1 | 3–4 | 1–3 days or more | Identify permissions, documentation and reproducible example required for release. | Pending |
| 21 | Consider shortening Chapter 3. | Jean's editorial judgment | 1 | 3 | 1–2 days | Consider later selective shortening; prepare concise justification of the framework for the defense. | Pending |

## Completion notes

### 1 — Kernel notation (2026-11-16)

Jean is correct: the proof of Lemma 3.29 must refer to `ker M = span{phi}`, not `ker A`.

The strong adjoint equation is `M p = g(phi)`, with `M = -div(D^n grad(.)) + Sigma_a - (nu Sigma_f)/k_eff`. The preceding remark already states that `M` is self-adjoint and its kernel is spanned by the primal fundamental eigenfunction `phi`. Therefore, after finding a particular solution `p_0`, all solutions have the form `p_0 + c phi`. The eigenvalue-stationarity condition fixes `c`.

Changed only `\mathcal{A}` to `\mathcal{M}` in that sentence in `chapters/optimisation/sections/neutronics.tex`. This is a notation correction; the argument is unchanged. Verified the surrounding definition, kernel remark and normalization condition. PDF not rebuilt yet; batch with subsequent manuscript corrections.

## Update log

- 2026-11-21: Archived both reviewer reports and Jean's correction email, with text copies, checksums and source metadata.

- 2026-11-20: Completed task 7. Replaced the supercritical-core clause in Example 3.1 with a requirement for minimum excess reactivity in a specified reference configuration with the control rods withdrawn. This expresses the intended available reactivity margin, rather than a requirement for supercritical steady operation. PDF rebuild pending.

- 2026-11-16: Saved the agreed 21-task ranking; completed task 1 in the LaTeX source.
