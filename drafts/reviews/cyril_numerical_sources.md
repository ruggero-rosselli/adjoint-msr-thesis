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

## Software-organisation column, 29 September 2026

Replaced the mostly uniform partitioned/monolithic column with the software arrangement, as requested. The algorithm distinction remains in the preceding prose. All ten classifications were checked against the existing full local papers:

- PoliMi / GeN-Foam / TRUST-NK: neutronics implemented in a CFD framework (OpenFOAM or TRUST); see Aufiero 2014, Cervi 2019, Tiberga 2020 benchmark section 4.3, and Ouazzani 2024 section 2.
- PHANTOM-SN / DGFlows: existing neutron and flow codes exchange fields; Tiberga 2020 solver paper, section 2.3.
- APOLLO3 / TRUST–TrioCFD: codes coupled through C3PO; Greiner 2023, section III. Added the library name to the accompanying prose.
- Moltres: neutronics uses the MOOSE Navier–Stokes module; Park and Munk 2022 methods. Griffin–Pronghorn: two MOOSE applications coupled through the framework; Jaradat 2024, section II.A. These are not described as equivalent forms of integration. The Moltres online theory documentation was also checked as a cross-check, not substituted for the cited 2022 implementation.
- Serpent / OpenFOAM: existing Monte Carlo code coupled to OpenFOAM. The row does not imply separate executables or a universally external interface: the CNRS implementation can integrate Serpent as a callable library, whereas the Groth-Jensen implementation exchanges fields between the codes.
- SEALION: a separate point-kinetics module and OpenFOAM-based nCFD module coordinated by a master iterator; Groth-Jensen 2021, section 4.2, pp. 6–7. Do not label it as point kinetics implemented directly in OpenFOAM.
- TFM–OpenFOAM: matrix-based kinetics implemented directly in OpenFOAM; Laureau 2017, sections 4.1 and 4.3. Monte Carlo supplies precomputed matrices, rather than being called within each coupled transient step.

No new bibliography entry was needed. The code set, neutron treatments, applications and table font size are unchanged.

Validation: `make pdf` completed successfully with no unresolved citations or references and no overflow in the comparison subsection. Table 2.2 was visually checked on PDF page 28 (printed page 14); all ten rows fit on one portrait page with unchanged font size and column widths.
