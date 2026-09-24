# Cyril review: numerical-model section, 24 September 2026

Scope: PDF comments 43--48 and new Section 2.2. The existing examples and figures
are retained. Deterministic models form the first subsection; direct Monte Carlo
coupling and models using precomputed Monte Carlo data form the second; a separate
Summary subsection ends with a table restricted to MSFR and fast-cavity examples.
The graphite-moderated MSRE remains a clearly identified contrasting application.

## Additional CNRS example

`Blanco2021Coupling`: J. A. Blanco, P. Rubiolo and E. Dumonteil, "Neutronic Modeling
Strategies for a Liquid Fuel Transient Calculation", EPJ Web of Conferences 247,
06013 (2021), DOI 10.1051/epjconf/202124706013. PHYSOR2020 meeting; 2021 is the
publication year registered by Crossref and printed on the publication. The root
agent added the entry after checking for duplicates.

The publication is a one-page conference poster, not a full-length journal article.
The publisher PDF returned HTTP403, and a ResearchGate PDF download did likewise.
The complete poster text (Study Case, Model, Results, Conclusions, references and
figure captions) was read on its public full-text page:
https://www.researchgate.net/publication/349495993_NEUTRONIC_MODELING_STRATEGIES_FOR_A_LIQUID_FUEL_TRANSIENT_CALCULATION
Metadata independently checked through:
https://api.crossref.org/works/10.1051/epjconf/202124706013

The original poster identifies LPSC/IN2P3/CNRS affiliations, the 2D CNRS square
cavity, Serpent/OpenFOAM coupling, the quasi-static separation of neutron amplitude
and shape, and diffusion/SP3 comparisons including stationary results and the
response to periodic heat-removal perturbations. These support the short added
paragraph. No general claims about superiority, precision or computational cost
were carried over. Its quasi-static method is distinguished from models built
entirely from precomputed Monte Carlo data.

## Existing sources rechecked for the table

- Tiberga et al. (2020), benchmark paper, Section 4.3: GeN-Foam neutron diffusion
  and incompressible Navier--Stokes coupled by fixed-point iteration (partitioned).
  Full local PDF read; extracted text: build/cyril-review/sources/tiberga2020.txt.
- Jaradat et al. (2024), Sections II/II.A: Griffin--Pronghorn specifically uses
  Picard coupling in the reported stationary cavity calculation; the availability
  of MOOSE JFNK does not make this application monolithic. Full local PDF read;
  extracted text: build/cyril-review/sources/jaradat2024.txt.
- Ouazzani et al. (2024), Sections 2.3 and 3: separate neutron and flow/thermal
  solves, with fixed-point updates; application is a simplified cylindrical
  MSFR-like core, explicitly not a realistic reactor design. The article mentions
  cavity verification but leaves its results for future publication, so the table
  names the reported cylindrical example instead.
- Park and Munk (2022), existing full-text audit: partitioned stationary solves;
  fully coupled Newton--Krylov transient solves. The table distinguishes both.
- Groth-Jensen et al. (2021), Sections 4.1--4.2: Serpent/OpenFOAM field exchange
  and separate SEALION point-kinetics/CFD modules. These are separate implementations.
- Laureau et al. (2017), Section 4: TFM module included in OpenFOAM outer coupling
  iterations, with neutron substeps inside thermal-hydraulic steps (partitioned).
- Cervi et al. (2019), Section 2.2, p. 233: the Monte Carlo comparison imports a
  bubble distribution computed in OpenFOAM. The revised paragraph describes this
  transfer explicitly and does not claim a two-way Monte Carlo thermal-feedback
  iteration in that example.

Other algorithm distinctions remain supported by the existing full-text audit in
`drafts/literature_review/section23_code_sources.md`. Table classifications describe
these published applications, not every capability of their code platforms.
