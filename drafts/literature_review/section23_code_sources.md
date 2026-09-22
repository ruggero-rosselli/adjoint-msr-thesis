# Section 2.3: published codes and calculation strategies

Source search and local full-text audit checked 18 September 2026.
Working notes, not manuscript prose. The supplied Zotero collection contains
99 PDFs; filename searches located the candidates without indexing their full
contents. Reading status and relevant comparison/methods/results sections are
recorded for the sources below. Extracted working text is in
`build/section23-fulltext/`, outside the manuscript sources.

## Agreed scope

Section 2.3 is the numerical, code-focused counterpart of Section 2.2: describe
published implementations and actual calculations using the physics just introduced.
There is no standalone verification subsection. The developed geometric-design
example moves to the opening of Section 2.4. Include foamForNuclear in the selection.

For each retained example, record the neutron model, the flow/heat model and
spatial resolution, the numerical coupling, and one reported calculation.
The user explicitly excludes a DNP-centred comparison: use Caprais to discover
codes and original references, without importing his classification by precursor
treatment. Precursor details below are source-audit records, not the organising
principle or proposed emphasis of Section 2.3.
Sharing a software framework does not imply a monolithic solution algorithm.
An article about a particular application establishes that application's methods,
not every capability or default of the software package.

## Caprais: starting point for the calculation strategies

### The PhD thesis: the comparison intended by the user

Mathis Caprais, *Delayed Neutron Precursor Advection-Diffusion-Decay in Molten
Salt Reactors: Pathline and Monte Carlo Approaches*, Université Paris-Saclay,
2025. Defended 17 October 2025; NNT `2025UPASP087`;
[HAL thesis record](https://theses.hal.science/tel-05372658v1).
Local PDF: `storage/QNP43XHL/Caprais - 2025 - Delayed Neutron Precursor Advection-Diffusion-Decay in Molten Salt Reactors  Pathline and Monte Car.pdf`.

**Chapter 2, printed pp. 31–43 / PDF pp. 32–44**, is the broad comparison sought.
Table 2.1 (p. 33 / PDF 34) summarises Monte Carlo strategies; Table 2.2
(p. 38 / PDF 39) covers deterministic implementations. Sections 2.3.1–2.3.4
distinguish embedding neutronics in CFD, solving precursors on the CFD side of
a code coupling, building precursor transport into the neutron solver, and the
pathline approach. Section 2.2 distinguishes direct precursor tracking from
sampling delayed-neutron emission from a CFD concentration field.

Use this thesis as a bibliographic starting point, then cite the original implementations
for their precise algorithms. Its comparison concerns stationary calculations;
transient coupling must be checked in each original paper. The thesis is broader
than the pathline article identified in the initial search. Added key:
`Caprais2025Thesis`, cited explicitly in the Section 2.3 opening to credit the
comparison. Author, title, institution, year and NNT were checked against the
supplied thesis cover and HAL cover sheet. Do not carry over general rankings of
numerical methods or assume every paper within a family uses the same scheme.

### Expanded inventory from Chapter 2, including the surrounding text

Checked Tables 2.1–2.2, the surrounding discussion and references [29]–[49].
This is an inventory of implementation families in that chapter, not a claim to
cover every MSR code. Reference numbers in this table belong to Caprais's thesis.
Several papers describe related implementations; one paper is not one new code.

| Implementation or approach | Where it appears in Caprais | What distinguishes it for our inventory |
| --- | --- | --- |
| PoliMi OpenFOAM solvers | Table 2.2: Aufiero [34], Cervi [36,45,31] | Diffusion and later SP3 implementations; retain the separate papers for their actual models and applications. |
| GeN-Foam | Table 2.2: Fiorina [35]; SP3 extension [48] in the discussion | A named multiphysics platform; do not conflate all OpenFOAM developments with GeN-Foam. The CROCUS application in [48] is not an MSR application. |
| Serpent–OpenFOAM couplings | Table 2.1: Aufiero [29,30], Cervi [31], Blanco [32], Groth-Jensen [33] | Several implementations of direct Monte Carlo/CFD coupling, not one universally shared algorithm. Cervi and Blanco also compare deterministic neutron models. |
| Laureau's TFM–OpenFOAM | **Margin note 2.8, printed p. 33**, references [40,41] | Precomputed Monte Carlo response matrices used for spatial neutron kinetics. The note cites Laureau's 2015 thesis and the OpenMC development published in the 2025 issue. |
| PHANTOM-SN / DGFlows | Table 2.2: Tiberga [47,37] | Discrete-ordinates transport and CFD, using discontinuous Galerkin discretisation. |
| APOLLO3 / TRUST–TrioCFD | Table 2.2: Greiner [38] | Coupling between existing neutron and CFD solvers; identify the neutron solver used in each reported calculation. |
| Griffin–Pronghorn | Table 2.2: Jaradat [39] | The cited study couples finite-element neutron diffusion with finite-volume thermal hydraulics in the MOOSE ecosystem. |
| TRUST-NK | Table 2.2: Ouazzani [46] | Multigroup diffusion implemented within TRUST, with internal coupling to its thermal-hydraulic solvers. Distinct from APOLLO3 coupled externally to TRUST. |

Table 2.1 also includes Caprais and Tomatis's 2025 stochastic proof of concept
[16]. Keep it in the bibliographic audit, but it need not become another
multiphysics reactor-code example in our section. Reference [42] describes
Serpent itself; [43] duplicates [34]; [44] is Blanco's thesis; [49] concerns a
Godiva application. These do not constitute four additional MSR code families.

Following Groth-Jensen [33] identifies **SEALION**, which is not explicitly named
in Caprais's comparison text. The publisher and DTU records describe a modified
point-kinetics model coupled to an OpenFOAM thermal-hydraulic solver, alongside
the paper's separate Serpent–OpenFOAM implementation. The user subsequently
supplied the original full paper, now checked in
`storage/DGLBQJKJ/Groth-Jensen et al. - 2021 - Verification of multiphysics coupling techniques for modeling of molten salt reactors.pdf`.
Sections 4.2–4.2.1, pp. 6–8, describe fixed flux and power shapes, Monte Carlo
kinetics parameters and a precomputed local-temperature reactivity map. Separate
meshes are used for kinetics, reactivity responses and OpenFOAM flow/heat. The
neutron amplitude is time-integrated with explicit Dormand–Prince RK5(4).
Sections 5–6, pp. 16–19, present stationary cavity states and power response to
periodic heat-removal changes. The spatial power shape is fixed: displayed changes
in fission-density shape require an additional Monte Carlo calculation. This is
not online Serpent coupling; that is the paper's other implementation.
[Publisher](https://doi.org/10.1016/j.anucene.2021.108578),
[DTU record](https://orbit.dtu.dk/en/publications/verification-of-multiphysics-coupling-techniques-for-modeling-of-/).

**Additional sources in our search, not entries in this comparison:** Moltres
and foamForNuclear (audited below), and optionally LiCore (local paper below).
Keep this provenance distinction when presenting the selection.

### Laureau: TFM and the optional LiCore contrast

Laureau et al. (2017), *Transient coupled calculations of the Molten Salt Fast
Reactor using the Transient Fission Matrix approach*, Nuclear Engineering and
Design **316**, 112–124, DOI `10.1016/j.nucengdes.2017.02.022`.
Local PDF: `storage/LKGKSLBG/Laureau et al. - 2017 - Transient coupled calculations of the Molten Salt Fast Reactor using the Transient Fission Matrix ap.pdf`.
Introduction and relevant Section 2 methods inspected: a modified Serpent
precalculates spatial neutron-production and timing matrices. Kinetics equations
reuse these matrices, with interpolation to represent temperature feedback,
coupled to OpenFOAM. This supplies a useful distinct strategy between directly
solving transport during coupling and retaining only a point-kinetics amplitude.
The reported applications include load following, overcooling and reactivity
insertion. Do not describe TFM as direct Monte Carlo at every coupling step.

Caprais [41] provides the newer reference: Laureau, Le Meute, Ligonnet and Merle,
*Tool Developments in the OpenMC Code: Correlated Sampling and Transient Fission
Matrix Approach Coupled to OpenFOAM*, Nuclear Science and Engineering **199**
(sup1), S342–S354 (2025), DOI `10.1080/00295639.2024.2357422`.
Metadata and broad scope verified with the
[ANS publisher record](https://www.ans.org/pubs/journals/nse/a_57837);
full article not yet read. Do not transfer detailed implementation claims from
the 2017 Serpent-based work to this OpenMC development.

Laureau et al. (2021), *The LiCore power plant simulator of the Molten Salt Fast
Reactor*, EPJ Web of Conferences **247**, 06030,
DOI `10.1051/epjconf/202124706030`.
Local PDF: `storage/VX66VUM3/Laureau et al_2021_THE LiCore POWER PLANT SIMULATOR OF THE MOLTEN SALT FAST REACTOR.pdf`.
Abstract and introduction inspected: modified point kinetics and a simple piston
flow model for faster-than-real-time fuel-circuit transients; comparison with
TFM–OpenFOAM calculations and integration into ALICES. An optional example of
a different calculation objective and model resolution, not a code extracted
from Caprais's Chapter 2.

### TRUST-NK: original paper checked

Ouazzani, Gorsse and Gerschenfeld (2024), *Coupled neutronics and thermal-hydraulics
using TRUST-NK for high performance computing in molten salt reactor simulation*,
EPJ Web of Conferences **302**, 03007,
DOI `10.1051/epjconf/202430203007`.
Local PDF: `storage/XZ8H96E7/Ouazzani et al. - 2024 - Coupled neutronics and thermal-hydraulics using TRUST-NK for high performance computing in molten sa.pdf`.
Section 2 describes multigroup diffusion, stationary and transient formulations,
internal coupling to other TRUST solvers, PolyMAC finite volumes for diffusion
and potentially different thermal-hydraulic meshes/discretisations. This
supports treating TRUST-NK separately from APOLLO3–TRUST.

### Proposed classification: independent axes, applied to published calculations

1. **Neutron representation:** point kinetics; spatial diffusion/SP3;
   angular transport (e.g. SN); direct Monte Carlo; precomputed transport-response
   matrices (TFM). Multiple choices can coexist in one software platform.
2. **Flow and heat representation:** system/lumped/1D models, spatial CFD or
   multiscale coupling; core versus circuit domain. This distinguishes the
   questions a calculation can answer, not an unconditional accuracy ranking.
3. **Numerical coupling:** shared framework or interfaced solvers; exchanged
   fields and mesh transfers; partitioned iterations or simultaneous solution;
   stationary convergence and transient time-stepping. Software architecture
   and mathematical solution strategy are separate attributes.

Record the **calculation objective and reported application** for every example
(stationary power/temperature distribution, criticality, prescribed transient,
plant operation). These explain why the numerical choices were useful.

Proposed narrative: briefly establish these choices, then compare representative
calculations by neutron treatment, using the flow/heat and coupling axes in a
compact table. Give TFM an explicit place; do not force it into a binary
Monte Carlo-versus-deterministic taxonomy. Keep detailed precursor algorithms
out of the organising narrative. This is a proposal pending discussion.

### Pathline method

Mathis Caprais, André Bergeron, Nathan Greiner and Daniele Tomatis,
*A New Calculation Method Using Pathlines for Delayed Neutron Precursors in Liquid
Nuclear Fuels*, Nuclear Science and Engineering **200**(sup1), S466–S484 (2026).
[Published article](https://doi.org/10.1080/00295639.2025.2458345);
[open author version](https://arxiv.org/html/2410.19476v1).
Published online 12 March 2025; final issue March 2026. Use the final issue year.

The author version's Introduction distinguishes neutron/precursor equations
implemented within a CFD framework from precursor transport handled by CFD and
exchanged with an existing neutron solver. Its own method instead integrates the
precursor equation along fluid trajectories. Sections 4–5 couple this method to
discrete-ordinates neutron transport on the stationary CNRS cavity cases.
The investigated formulation neglects precursor diffusivity. This is a useful
classification and method paper, not an exhaustive comparison of all MSR codes.
Full author-version introduction, formulation and application inspected; published
metadata verified separately. Proposed key: `Caprais2026Pathlines` (not yet added).

### Extension to turbulent diffusivity

Mathis Caprais and André Bergeron, *An iterative scheme to include turbulent
diffusion in advective-dominated transport of delayed neutron precursors*,
Annals of Nuclear Energy **215**, 111251 (2025).
[Published article](https://doi.org/10.1016/j.anucene.2025.111251);
[open author version](https://arxiv.org/html/2411.03788v1).

Sections 2–5 treat diffusion as an iteratively updated source while integrating
advection and decay along pathlines. The application is a 2D recirculating pipe
with a prescribed turbulent flow solution; thermal feedback is excluded from
this test. Comparison is against a finite-volume precursor discretisation.
Useful alongside the first paper when discussing the diffusivity retained in 2.2.
Author-version sections inspected and publication metadata checked. Proposed key:
`Caprais2025TurbulentDiffusion` (not yet added).

### Optional application and stochastic extension

- Caprais, Greiner and Bergeron (2025), *Application of the Pathline Method to the
  Aircraft Reactor Experiment*: [full author version](https://arxiv.org/html/2502.17014v1),
  [M&C 2025 conference programme](https://www.ans.org/meetings/mc2025/session/view-3011/).
  Sections 3.3–4 describe APOLLO3/TrioCFD coupling, pathline precursor calculation,
  recirculation and the ARE L-7 flow-change experiment. This provides a concrete
  reactor application. The preprint is not a substitute for the exact final
  proceedings metadata. Full author-version methods/results inspected.
- Caprais and Tomatis (2025), *Stochastic Method for Delayed Neutron Precursors
  Transport in Liquid Fuel*: [author version](https://arxiv.org/html/2501.14332v1),
  [M&C 2025 programme](https://www.ans.org/meetings/mc2025/session/view-2999/).
  A 1D Monte Carlo demonstration incorporating precursor advection and diffusion;
  retain only if a stochastic precursor example helps the final narrative.

## Core examples to consider

### foamForNuclear / GeN-Foam: platform and MSRE application

Giovanni Nervi, Thomas Guilbaud, Carlo Fiorina, Mathieu Hursin and Alessandro
Scolaro, *foamForNuclear: A unified OpenFOAM multi-physics platform for nuclear
applications*, Progress in Nuclear Energy **193**, 106250 (March 2026).
[Published article](https://doi.org/10.1016/j.pnucene.2026.106250);
[original open PDF](https://infoscience.epfl.ch/bitstreams/80ff9607-28c6-42d0-abae-db177014799d/download).

The platform combines and extends GeN-Foam and OFFBEAT. GeN-Foam is its default
multiphysics application. **Full local text checked:** Section 2.2, p. 4, Eq. (9)
explicitly implements precursor advection–diffusion–decay, with prescribed or
mapped velocity. Pages 4–5 describe diffusion, SP3 and discrete-ordinates
neutronics, plus hybrid point kinetics retaining spatial precursor transport.
Sections 3.3–3.4, pp. 7–9, describe mesh mappings and configurable nested Picard
iterations. The framework supports both loose coupling and iteration over chosen
subsets of solvers. Section 2.4, p. 6, describes external Serpent coupling.

The showcased applications are not MSR-specific; pair with the application below.
No transported decay-heat model was established from this paper.
Local PDF: `storage/GFUNMTJH/Nervi et al. - 2026 - foamForNuclear A unified OpenFOAM multi-physics platform for nuclear applications.pdf`.
Printed and PDF pagination coincide. Proposed key: `Nervi2026FoamForNuclear`.

Rok Krpan, Cole Gentry, Jean C. Ragusa, Kevin Clarno and Carlo Fiorina,
*A full-resolution multiphysics model of the Molten Salt Reactor Experiment*,
Annals of Nuclear Energy **235**, 112314 (September 2026).
[Published article](https://doi.org/10.1016/j.anucene.2026.112314);
[institutional record](https://scholars.library.tamu.edu/vivo/display/n1610176SE).

**Full local text checked:** Sections 3.1–3.4, pp. 3–5, describe finite-volume
flow/heat transfer with PIMPLE and k–omega SST URANS, coupled to Serpent 2
neutron–photon transport. At prescribed 10 MW, heating is sent to GeN-Foam and
temperature/density returned to Serpent; CFD settles to stationary fields.
The reported application is a coupled stationary vessel calculation, not a
reactor transient. The geometry is the moderated MSRE, not an MSFR cavity.

**Scope correction:** Section 5.2.1, p. 8, explicitly excludes DNP recirculation
from the reported multiplication factors. The conclusion, p. 16, leaves the
complete primary loop and DNP/reactor dynamics for future work. Use Nervi for
implemented precursor transport and Krpan for this actual coupled application.
Table 6, pp. 9–10, separates fission, neutron and gamma heating by region, giving
a concrete example of local heating differing from local fission power. This is
not evidence of transported decay heat.

Local PDF: `storage/N3RE42L2/Krpan et al. - 2026 - A full-resolution multiphysics model of the Molten Salt Reactor Experiment.pdf`.
Printed and PDF pagination coincide. The `93PEQZN7` copy has identical extracted
text despite a different binary hash. Proposed key: `Krpan2026MSRE`.

**Purpose and figure recheck, 22 September 2026:** Section 3.4 describes Monte
Carlo as the most detailed steady-state neutron option in the platform; Sections
5.2 and 6 compare the model with benchmark values, flow measurements and earlier
calculations. This supports discussing detailed stationary calculations as a way
to assess simpler approximations. It does not establish the coupled calculation
as an error-free reference solution or a formal benchmark for another solver.
The authors also discuss design and reconstruction of uncertain geometry.

Distinguish the comparisons: flow results in Sections 5.2.2–5.2.4 use the water
mock-up conditions; Section 5.2.5 uses actual salt properties for the temperature
calculation. Measured reactor temperature fields were unavailable, so the
temperature comparison is with the earlier simplified calculation, not with
temperature measurements. Figure 34 (p. 15), showing the horizontal temperature
field and channel-scale detail, replaces the coupling flowchart in Section 2.3.
Extraction and attribution are recorded in
`figures/background/numerical_models_sources.md`.

### APOLLO3 / TRUST–TrioCFD: coupling existing solvers

Nathan Greiner, François Madiot, Yannick Gorsse, Cyril Patricot and Guillaume
Campioni, *A New Calculation Strategy for Molten Salt Reactor Neutronic–Thermal-
Hydraulic Analysis Implemented with APOLLO3® and TRUST/TrioCFD*, Nuclear Science
and Engineering **197**(12), 3000–3021 (2023).
[Published article](https://doi.org/10.1080/00295639.2023.2197043);
[publisher abstract](https://wx1.ans.org/pubs/journals/nse/a_54615).

**Full local text checked:** Section III.A–D, local article pp. 4–6 / PDF pp. 5–7,
identifies MINARET discrete-ordinates/DG and MINOS diffusion/SPn solvers,
TRUST-side precursor transport, and C3PO/MEDCoupling field exchange.
For stationary calculations, outer Picard iterations alternate neutronics and
thermal hydraulics. TRUST time-marches flow, temperature and precursor equations
to stationarity. The affine neutron iteration keeps the external delayed source
fixed within its inverse-power loop and normalises to prescribed power; precursor
concentrations are refreshed at the outer coupling level.

The comparison scheme instead recalculates precursors at each neutron power
iteration. The measured factor-two speedup concerns benchmark step 1.1, not an
established universal gain. Section III.D.3 gives sequential transient coupling
(CFD then neutronics, without iteration within the step). Section III.E specifies
P0–P0 mappings between different meshes. The CNRS application does not demonstrate
transported decay heat.
Local PDF: `storage/4L6ZCE9N/Greiner et al. - 2023 - A New Calculation Strategy for Molten Salt Reactor.pdf`.
It contains a publisher cover; PDF numbers are one greater than its article
page numbers. Existing key `Greiner2023` in both active bibliographies.

An optional real-reactor follow-up is Martin et al. (2025), *Coupled
Neutronics-Thermal-Hydraulic Modeling of a Molten Salt Reactor: The Aircraft
Reactor Experiment*, NSE **199**(sup1), S994–S1005,
[DOI](https://doi.org/10.1080/00295639.2024.2328964).
The publisher abstract reports nominal conditions, effective delayed fraction
versus flow and a rod-withdrawal transient; full text not inspected.

### Moltres: finite-element implementation of the coupled equations

Sun Myung Park and Madicken Munk, *Verification of Moltres for multiphysics
simulations of fast-spectrum molten salt reactors*, Annals of Nuclear Energy
**173**, 109111 (2022).
[Published article](https://doi.org/10.1016/j.anucene.2022.109111);
[full author-hosted PDF](https://arfc.npre.illinois.edu/papers/park_verification_2022.pdf).

Introduction, pp. 1–3, compares codes and coupling strategies. **Local full text
checked:** Section 3.2, p. 6, uses continuous linear finite elements for flux,
velocity, pressure and temperature, and DG0 elements for precursors. SUPG/PSPG
stabilisation is specified. Stationary criticality uses segregated fixed-point
coupling to pseudo-transient thermal hydraulics; transients use a fully coupled
Newton–Krylov solve with BDF2.

The CNRS cavity runs neglect precursor diffusion at the specified high Schmidt
number. A decay-heat capability is mentioned but is not exercised by these cases.
Thus a common framework does not mean identical coupling strategies in steady
and transient calculations. Local PDF:
`storage/FDG8K5BX/Park and Munk - 2022 - Verification of moltres for multiphysics simulations of fast-spectrum molten salt reactors.pdf`.
Printed/PDF pagination coincide. `Park2022` exists only in the archived draft
bibliography and is not yet available to the manuscript.

### Earlier OpenFOAM example: an MSFR transient

Aufiero et al. (2014), *Development of an OpenFOAM model for the Molten Salt Fast
Reactor transient analysis*, Chemical Engineering Science **111**, 390–401.
[DOI](https://doi.org/10.1016/j.ces.2014.03.003);
[institutional abstract and manuscript listing](https://re.public.polimi.it/handle/11311/789919).

**Full local text checked:** Sections 3.1–3.3, pp. 392–394 / PDF pp. 3–5, use
finite volumes on a shared mesh, one-group neutron diffusion, eight DNP groups,
three transported DHP groups, RANS flow and temperature feedback. The appendix,
p. 400 / PDF 11, gives common turbulent diffusivity for DNPs and DHPs with
Schmidt number 0.85. This paper directly illustrates the transported decay-heat
equation of Section 2.2.

Sections 3.4–3.5, pp. 394–396, explain fourth-order ESDIRK integration and
Picard iteration for neutrons, temperature and precursors. **Flow is updated
only once per time step with transient SIMPLE and held fixed during those
stages** (p. 396 / PDF 7). Do not call the whole coupled solver fully implicit.
The applications include a 2D reactivity insertion and 3D single-pump failure
(Section 4.2, p. 398 / PDF 9). This is the PoliMi OpenFOAM development, distinct
from GeN-Foam. Local PDF:
`storage/IH7T93HV/Aufiero et al. - 2014 - Development of an OpenFOAM model for the Molten Sa.pdf`.
Existing key `Aufiero2014OpenFOAM`, also `Aufiero2014` in `msr1D.bib`.

### PHANTOM-SN / DGFlows: precursors within the neutronics solver

Tiberga, Lathouwers and Kloosterman (2020), *A multi-physics solver for
liquid-fueled fast systems based on the discontinuous Galerkin FEM
discretization*, Progress in Nuclear Energy **127**, 103427.
[DOI](https://doi.org/10.1016/j.pnucene.2020.103427).

**Full local text checked:** Section 2.2, pp. 3–5, puts neutron transport and
DNP transport inside PHANTOM-SN, with an augmented flux/precursor criticality
eigenproblem at prescribed power (p. 4, Eq. 11). It also transports decay-heat
groups. Section 2.3, p. 5, describes exchange of heating, velocity, turbulent
viscosity and temperature with DGFlows. Stationary coupling iterates to
convergence; transients advance CFD then neutronics with extrapolated power.
Both solvers use discontinuous Galerkin elements. Applications include stationary
MSFR conditions and total loss of power. This is the distinct architecture
highlighted in Caprais Section 2.3.3 and should enter the main candidate list.

Local PDF: `storage/V6RLEVI3/Tiberga et al. - 2020 - A multi-physics solver for liquid-fueled fast syst.pdf`.
Printed and PDF pagination coincide. Existing `Tiberga2020` in `msr1D.bib`
conflicts with the different benchmark paper; resolve as noted below.

## Comparative and optional sources

- Tiberga et al. (2020), *Results from a multi-physics numerical benchmark for
  codes dedicated to molten salt fast reactors*, ANE **142**, 107428:
  [DOI](https://doi.org/10.1016/j.anucene.2020.107428),
  [full original PDF](https://repository.tudelft.nl/file/File_eaf2c38a-2085-4827-a7e0-0fccc9b552c8).
  Section 4, pp. 5–6, compares CNRS OpenFOAM, PoliMi OpenFOAM, PSI GeN-Foam and
  Delft PHANTOM-SN/DGFlows. The last pair uses discontinuous Galerkin elements,
  with neutron **and precursor** balances in PHANTOM-SN, unlike CFD-side
  precursors in Greiner. Useful for comparing implementations without restoring
  a verification subsection. Full original text inspected.
- Jaradat, Choi and Abou-Jaoude (2024), Griffin–Pronghorn CNRS study:
  [DOI](https://doi.org/10.1080/00295639.2024.2306702),
  [full INL-hosted paper](https://nric.inl.gov/content/uploads/34/2024/12/Verification-of-Griffin-Pronghorn-Coupled-Multiphysics-Code-System-Against-CNRS-Molten-Salt-Reactor-Benchmark_opt.pdf).
  Section II.A and Table I describe finite-element neutron diffusion coupled to
  finite-volume flow, heat and precursor transport, with Picard iteration and
  field transfers. Another useful numerical contrast; optional if Moltres and
  APOLLO3 already cover enough. Existing key `Jaradat2024GriffinPronghornCNRS`.
- Yang et al. (2022), PROTEUS-NODAL/SAM:
  [DOI](https://doi.org/10.1016/j.anucene.2021.108889).
  Publisher abstract establishes MSFR stationary/transient and MSRE flow-change
  applications. Reserve for broader core/system coverage; full article not read.

## First manuscript draft and bibliography checks

First Section 2.3 draft is in `chapters/background/sections/numerical_models.tex`,
with `comparison.tex`, `spatial.tex`, `monte_carlo.tex` and `reduced.tex` under the
matching subdirectory. It includes a compact inventory table and three narrative
subsections, with SEALION and TFM as different neutron-model reductions. There
is no verification subsection and no DNP-centred classification. The original
2017 TFM application supports the prose; the 2025 OpenMC extension remains a
candidate for a later revision, pending full-text reading.

Validation: `make pdf` produces the 160-page manuscript, with Section 2.3 on
printed pp. 17–20 (PDF pp. 31–34), including its comparison table. All four pages
were rendered and inspected. The section has no overfull boxes or undefined
citations/references; existing warnings elsewhere and pre-existing duplicate
bibliography keys, including `Greiner2023`, remain. Thirteen distinct source
keys are cited in the new section.

Use Caprais's thesis Chapter 2 to discover implementations, with the expanded
inventory and independent classification axes above. A representative selection
can contrast spatial deterministic calculations, direct Monte Carlo/CFD coupling,
and TFM-based transient calculations, with a brief point-kinetics/system example
if useful. Select examples by the numerical choices and applications they
illustrate, not by precursor treatment or simply because the code has a name.
Include foamForNuclear and its published MSR application. The final selection
and subsection structure remain to be discussed; an inventory entry does not
automatically warrant its own paragraph in the manuscript.

Both `bibliography/references.bib` and `bibliography/msr1D.bib` are loaded.
The draft adds seven verified entries: `Fiorina2015GeNFoam`, `GrothJensen2021`,
`Krpan2026MSRE`, `Laureau2017TFM`, `Nervi2026foamForNuclear`,
`Ouazzani2024TRUSTNK` and `Park2022Moltres`. Other sources remain candidates.
Bibliography audit:

- Resolved the `Tiberga2020` key collision: retain that key for the ANE benchmark
  in `references.bib`; rename the DG solver paper in `msr1D.bib` to
  `Tiberga2020DG` (PNE **127**, 103427, DOI `10.1016/j.pnucene.2020.103427`).
  All six pre-existing active citation sites refer to the benchmark, so their
  keys are unchanged. The new section cites the solver with its distinct key.
- `Greiner2023` appears twice for the same work; avoid adding another entry.
- `Aufiero2014OpenFOAM` and `Aufiero2014` refer to the same DOI.
- The archived `msr_models.bib` is not loaded; its `Park2022` author initial `B.`
  is wrong. The new active `Park2022Moltres` entry correctly names Sun Myung Park.
