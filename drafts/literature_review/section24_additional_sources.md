# Additional reactor-sensitivity sources

Search and manuscript revision, 21 September 2026. This supplements the
[first-draft source audit](section24_sources.md). Section 2.4.4 now covers
geometric perturbations, depletion, code chains, coupled criticality, transients
and circulating fuel, followed by two examples of global MSR sensitivity
analysis. This is a targeted literature search, not an exhaustive review.

## References recovered from the 1D paper

The supplied paper is Rosselli et al., *Adjoint Sensitivity Analysis of a 1D
Stationary Neutronics–Thermal Hydraulics–Coupled Molten Salt Reactor*, published
online 10 April 2026, DOI `10.1080/00295639.2026.2641981`:

`storage/8RTFFCDY/Rosselli et al. - 2026 - Adjoint Sensitivity Analysis of a 1D Stationary Neutronics–Thermal Hydraulics–Coupled Molten Salt Re.pdf`

Its introduction and reference list identify Gandini (1967), Williams (1979),
Abdel-Khalik (2012) and Linden et al. (2023); its geometric-sensitivity discussion
also cites Favorite and Bledsoe (2010). All five already had bibliography keys.

| Key | Evidence read and use in the revision |
| --- | --- |
| `Gandini1967` | Historical GPT reference recovered from the 1D paper and the previously read 1987 review. The original 1967 article was not recovered; no new detailed claim is based on it. |
| `Williams1979` | Historical depletion-perturbation reference, also discussed in Linden's full paper. Original journal text not recovered. The author's preceding ORNL/TM-5958 report was identified, but not downloaded. |
| `Favorite2010` | Full paper in `papers/538b4d61-033b-90c1-2fec-e915d025d017.pdf`. Transport eigenvalue sensitivities to specified interface displacements; spherical and cylindrical tests. Do not generalise these results to unrestricted shape optimisation with thermal or flow feedback. |
| `ABDELKHALIK201249` | The 1D paper and the published abstract support the broad code-chain description. Full text was not located. No detailed claim about its algorithm, cost or verification is added. |
| `Linden2023` | Full paper in `storage/F6JWDNK9/Linden et al. - 2023 - Depletion Perturbation Theory in decay heat calcul.pdf`. APOLLO3/MENDEL, irradiation history, decay-heat sensitivities and nuclear-data uncertainty. This concerns radioactive-inventory evolution, not spatial precursor circulation. |

## Further papers incorporated

| Key and primary source | Evidence and scope |
| --- | --- |
| `Stripling2013`, [author manuscript](https://www.mcs.anl.gov/papers/1963-1011.pdf), DOI `10.1016/j.anucene.2012.08.019` | Read the actual manuscript, especially Sections 4–5. Differential/algebraic neutron–nuclide adjoints, operating constraints, 1D burnup example extended with heat conduction. The manuscript predates the final 2013 publication. Do not infer bidirectional temperature-dependent nuclear feedback from the inclusion of heat conduction alone. |
| `Gilli2013`, DOI `10.1016/j.anucene.2012.10.003` | Supplied full text: `storage/RLBK5WIG/Gilli et al. - 2013 - Applying second-order adjoint perturbation theory .pdf`. Sections 2–3 and conclusion: second-order adjoints, depletion and point kinetics with lumped fuel/coolant temperature feedback. Establishes an older coupled-transient precedent. |
| `Maldonado2026TightlyCoupled`, [publisher record](https://www.tandfonline.com/doi/abs/10.1080/00295639.2025.2607303), [author-uploaded full text](https://www.researchgate.net/publication/400492540_Tightly_Coupled_Adjoint-Based_Perturbation_Theory_for_Dynamics_and_Heat_Transfer_Multiphysics_for_Nuclear_Transients) | Read Sections III–V. CAPTAIN: coupled transient sensitivities. Verification uses spatially uniform temperature and one delayed-neutron group. Online publication: 4 February 2026, despite the 2025 DOI suffix. Distinct from their earlier paper, DOI `10.1080/00295639.2025.2465220`. |
| `Cervi2022GlobalSensitivity`, [publisher/full text](https://www.mdpi.com/2673-4362/3/4/16) | Read Sections 3–7. Global statistical sensitivity measures applied to OpenFOAM calculations inform a reactor-control surrogate. Not an adjoint-gradient study; no claim that global analysis uniquely captures feedback. |
| `Liu2025MSRSensitivity`, [publisher/full text](https://www.mdpi.com/1996-1073/18/9/2179) | Read Sections 2–5. RELAP5-TMSR/RAVEN, MSRE steady and transient calculations, random sampling and statistical sensitivities. Neither an adjoint nor a Sobol decomposition. |

New public PDFs and local text extracts are in the ignored
`build/section24-expanded-sources/` directory. The Stripling and Maldonado full
texts were read through the browser; their PDFs were not downloaded.

## Important unresolved lead

Jeong's **2019** UNIST thesis, *Study on the Multiphysics Modeling of Molten Salt
Reactor Using Adjoint-based Sensitivity Analysis Method*, is listed in the
[official repository](https://scholarworks.unist.ac.kr/handle/201301/72690?mode=full).
The repository accession date is not the thesis date. Its full text was not
found locally or obtained from the repository.

The [research group's page](https://neths.unist.ac.kr/research-3/multiphysics-simulation-tool-for-liquid-fueld-msr-with-openfoam/)
identifies `msrAdjointFoam`, coupled OpenFOAM models and adjoint sensitivity
analysis, and cites an IS-ReCTHA 2018 presentation by Jeong, Cervi, Cammi and Bang.
This is a reason to obtain the thesis before making claims about what earlier
spatial MSR adjoints did or did not resolve. The current comparison describes
the **2020 journal paper**; its 1D scope must not be attributed to all of Jeong's
work. Unofficial indexed excerpts are discovery leads, not verified evidence.

## Integration

Four new keys were added; existing entries were reused for the remaining works.
The Linden volume/article number and two DOI fields were corrected. Existing
duplicate keys across the two active bibliography files are outside this edit.
The detailed Perkó/Jeong comparison from the first draft is retained.

Validation: `make pdf` succeeds; all 14 citation keys in the subsection resolve,
and each new key has exactly one definition. Printed pp. 26–28 (PDF pp. 40–42)
were rendered and inspected. No undefined citations or cross-references, and no
overfull boxes in the revised subsection. Existing bibliography warnings remain.
