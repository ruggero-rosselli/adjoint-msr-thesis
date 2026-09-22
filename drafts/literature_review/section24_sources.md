# Section 2.4: sensitivity methods and applications

Full-text checks for the first manuscript draft, 21 September 2026. These are
working source notes, not manuscript prose. Local text extracts are retained in
the ignored `build/section24-fulltext/` directory.

The subsequent expansion of the reactor-applications subsection, including
references recovered from the 1D paper and recent studies, is documented in
[section24_additional_sources.md](section24_additional_sources.md).

**Revision, 22 September 2026:** the global-sensitivity overview now retains
only Sobol's example; the Morris discussion is removed. After the
continuous/discrete diagram, the discussion is limited to broad trade-offs and
the motivation for adapting and coupling existing industrial codes. The earlier
stabilisation and solver-iteration discussion is removed. A short paragraph
introduces AD and cites `AllaireGfrerer2024AutoFreeFEM` for symbolic automation
of variational derivations, without treating AutoFreeFEM as differentiation of
the complete numerical solver. The first-draft reading records below are kept
for provenance, including sources no longer cited in this subsection.

The user supplied HAL preprint `hal-04645701v1`. Its published version is already
in `storage/QIG4CWJ6/Allaire and Gfrerer - 2024 - Autofreefem automatic code generation with FreeFEM and LaTex output for shape and topology optimiza.pdf`.
Sections 1, 3–4 and the conclusion establish the symbolic weak-form/Lagrangian
workflow and generation of adjoints, shape derivatives, FreeFEM code and LaTeX
documentation. The [publisher record](https://doi.org/10.1007/s00158-024-03917-5)
confirms Allaire and Gfrerer, *Structural and Multidisciplinary Optimization*
67(12), article 213 (2024). The bibliography cites this version of record.

## Scope and source roles

The section starts from the documented reactor-design example, defines responses
and local/global sensitivities, explains finite differences, tangent and adjoint
methods with a short algebraic derivation, and distinguishes continuous and
discrete formulations. The application review then connects GPT to coupled
criticality and circulating fuel. The full variational derivation remains in
Chapter 3; its existing design example is left for the agreed later editing pass.
Chapter 1 still owns the objectives and contributions. Section 2.5 is not drafted
in this change.

| Key | Material checked | Use and limits |
| --- | --- | --- |
| `schmitt_shape_2014` | Supplied paper, pp. 1–5 and 8–11 | EDF R&D research example: minimise the reactivity effect of a **1% sodium-density decrease**, varying internal material interfaces and plutonium distribution. Fuel volume, nominal reactivity and power-distribution constraints are included. This is not full coolant voiding or evidence of routine industrial optimisation. |
| `Giles2000` | Supplied paper, Sections 2–3, especially 2.5 and 3.5 | Tangent/adjoint algebra, cost scaling, continuous/discrete routes and boundary conditions. Publisher and Oxford records confirm volume 65, pp. 393–415, year 2000; the PDF copyright line says 2001. Corrected the DOI and metadata in both existing entries. |
| `Cacuci2003` | Publisher preview and contents | General sensitivity and uncertainty framework; continuous/discrete coupled reactor problems are treated in Chapter V. Corrected the existing entry type to `book` in both bibliographies. The preview does not expose the complete uncertainty-propagation derivation; the covariance formula in the draft follows directly from the stated first-order expansion. No unverified equation/page pinpoint is supplied. |
| `Morris1991` | Original paper, Section 2, especially p. 163 | Screening by finite elementary effects sampled across the input domain. Variation can reflect nonlinearity or interactions; it does not distinguish them by itself. The draft does not attribute the later absolute-mean variant to this paper. |
| `Sobol2001` | Original paper, pp. 271–274 and Section 5 | Variance decomposition and total effects for independent inputs. The draft states the finite, nonzero response-variance condition and the dependence on input distributions. |
| `Christianson1994` | Author version, p. 2 and pp. 7–9 | Chain-rule differentiation and derivatives of converged fixed points. The method separately converges the primal state and reverse iteration; both stopping errors matter. It supports the distinction between residual sensitivities and derivatives of a finite solver sequence. |
| `Gandini1987` | Supplied chapter, pp. 205–215, Sections 4.1.2–4.1.5 (pp. 279–291) | From reactivity perturbations to response-specific generalised adjoints; critical null mode and normalisation. GPT is not described as intrinsically restricted to uncoupled linear physics: the chapter also discusses nonlinear and temperature-coupled systems. |
| `Perko2013` | Supplied paper, Sections II and the slab applications, printed pp. 118–138 | Coupled criticality constraints and stationary adjoints. One-dimensional two-group diffusion/heat-conduction slab, subsequently with equilibrium xenon. No circulating-fuel or momentum model in these applications. The general theory mentions geometry, but the reported examples do not demonstrate shape derivatives. |
| `Jeong2020` | Supplied paper, Sections 2.2–2.3, Tables 2 and 4, Section 3.3 | One-dimensional periodic loop, one-group neutronics, eight DNP and three DHP groups, advective energy balance and feedback. Prescribed mass flux, no momentum solve. Thirty-nine parameters include flow and heat-removal inputs, but no demonstrated geometric derivative. Analytically derived differential adjoints are subsequently discretised by finite differences. |

## Coupled-model comparison: points to preserve

- Perkó distinguishes fixed power with a variable eigenvalue, fixed criticality
  with variable power, and both fixed by adjusting a control parameter. These
  are different derivative problems, not interchangeable normalisations.
- Jeong's reference flux is normalised to 3000 MW. The displayed sensitivity
  state comprises flux, temperature and precursor fields; it does not explicitly
  include eigenvalue sensitivity or a differentiated power constraint. This
  observation concerns the displayed sensitivity system, **not** the presence
  of the eigenvalue in the primal neutron equation.
- Jeong's artificial test functional sums integrals of fields and is not reactor
  power. The manuscript instead mentions the separately reported fission- and
  decay-heating responses. Do not infer exact discrete consistency from the
  paper's derivative comparisons.
- Neither paper justifies a claim that this thesis is the first coupled reactor
  adjoint or the first liquid-fuel sensitivity study. The useful distinctions
  concern constraints, resolved flow, geometry and the derivative target.

## Locations and primary records

Supplied local originals:

- `storage/NMY7VQC5/Schmitt et al. - 2014 - Shape optimization of a sodium cooled fast reactor.pdf`
- `storage/8UVZALRW/Giles et Pierce - 2000 - An Introduction to the Adjoint Approach to Design.pdf`
- `storage/NGE8L5ID/Gandini - 1987 - Generalized Perturbation Theory (GPT) Methods. A H.pdf`
- `storage/GBTK9M75/Perkó et al. - 2013 - Adjoint-Based Sensitivity Analysis of Coupled Crit.pdf`
- `storage/HPVEBTYG/Jeong et al. - 2020 - Adjoint-based sensitivity analysis of circulating .pdf`

Additional full-text or publisher sources:

- [Morris original paper](https://www.stat.cmu.edu/technometrics/90-00/vol-33-02/v3302161.pdf), DOI `10.1080/00401706.1991.10484804`.
- [Sobol original paper](https://www.andreasaltelli.eu/file/repository/Sobol_2001.pdf), DOI `10.1016/S0378-4754(00)00270-6`.
- [Christianson author version](https://uhra.herts.ac.uk/id/eprint/421/1/903839.pdf) and [institutional record](https://uhra.herts.ac.uk/id/eprint/421/), DOI `10.1080/10556789408805572`.
- [Cacuci publisher preview](https://api.pageplace.de/preview/DT0400.9781135442989_A39137996/preview-9781135442989_A39137996.pdf), DOI `10.1201/9780203498798`.
- [Giles and Pierce publisher record](https://link.springer.com/article/10.1023/A:1011430410075) and [Oxford record](https://ora.ox.ac.uk/objects/uuid%3Ae6287488-b868-4dda-bfc4-d48db5477b07).

## Diagram and algebra

`figures/background/adjoint_routes.tex` is an original TikZ diagram of the two
orders of differentiation and discretisation. It is now included directly with
`\input`, uses the thesis body font, and fills `\linewidth` without scaling the
text. The adjacent standalone PDF is no longer used. Rebuild with the manuscript:

```sh
make pdf
```

The algebra uses the same sign convention as Chapter 3:
`L u_alpha'(e_i) = -b_i`, `L^T v = -j`, hence `s_i = J_{alpha_i} + v^T b_i`.
Notation aligned on 22 September 2026: state `u_alpha`, adjoint `v`, state
Jacobian `L`, and `n` input parameters, as in `sec:sensitivity_design_parameters`.
The discrete state dimension is denoted by `N`. The response derivative vector
is `j = partial J / partial u`; nabla is reserved for spatial gradients.
Invertibility is assumed for the complete constrained state system, not for an
unconstrained critical neutron operator.

## Validation

`make pdf` completed successfully. The draft occupies printed pp. 22–27
(PDF pp. 36–41), with Table 2.3 and Figure 2.8. All nine cited keys resolve;
there are no undefined citations or cross-references and no overfull boxes
reported for the new section. The diagram and rendered section pages were
inspected. Existing bibliography warnings about duplicate keys and unrelated
metadata remain outside this change.
