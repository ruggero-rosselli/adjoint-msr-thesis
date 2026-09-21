# Chapter 2: physical foundations and sensitivity analysis of molten salt reactors

Revised narrative skeleton, 15 September 2026, following Cyril's feedback and
our discussion. The working budget remains about 25 pages. The previous plan,
the first reactor-physics draft and the editorial samples are preserved in
commit `b9d2222`.

## Reading progression and scope

Start with the early experiments and breeder studies, then compare a reasoned
selection of contemporary concepts. Narrow this comparison to the homogeneous,
circulating liquid-fuel core considered in the thesis, with the MSFR as the
reference concept. Explain its spectrum and fuel circuit together. This
progression motivates spatial flow, heat and precursor equations.
Introduce these coupled equations directly, then compare practical models and
the sensitivity methods used to analyse their responses.

The provisional reader is comfortable with engineering mathematics and PDEs but
has limited reactor-physics knowledge. Explain flux, reaction rates, neutron
energy and delayed emission before relying on them. Reuss and Bird remain the
textbook foundations; circulating fuel determines the order of presentation.

Chapter 1 owns the broad motivation, objectives, contributions and manuscript
organisation. Chapter 2 establishes the physical and bibliographic basis for
those statements. Its closing section draws the model and method choices
supported by that evidence.

| Section | Purpose in the argument | Working length |
| --- | --- | ---: |
| 2.1 Molten salt reactor concepts and scope | Identify the relevant architecture and spectrum through comparison with other designs | 4 pages |
| 2.2 Coupled physics of circulating-fuel reactors | Introduce quantities, governing equations, feedback and calculation constraints together | 10 pages |
| 2.3 Numerical approaches and published MSR codes | Illustrate the coupled calculations of Section 2.2 through published implementations | 3 pages |
| 2.4 Sensitivity methods and their applications | Define the sensitivity problem, compare methods and examine the relevant literature | 7.5 pages |
| 2.5 Model and methodological choices | Draw the modelling and sensitivity-method conclusions | 0.5 page |

Lengths include equations, tables and figures, and exclude the bibliography.
The old Section 2.2 and the physical part of the old Section 2.3 are merged into
the new Section 2.2. The remaining model comparison becomes a shorter Section 2.3.

The real reactor motivates a three-dimensional formulation. The demonstrated
problems in this thesis remain a one-dimensional loop and a two-dimensional
cavity. Neither the general equations nor the sensitivity framework is claimed
to apply only to the MSFR, or to fast-spectrum reactors.

## Detailed narrative skeleton

### 2.1 Molten salt reactor concepts and scope

**Reader outcome:** know which reactor class motivates the thesis, why its
spectrum and architecture are chosen, and why its description requires spatial
neutron, flow, heat and precursor fields.

The section opening contains the general definitions of liquid fuel, neutron
spectrum and moderation. Preserve the reviewed explanatory prose while keeping
these definitions outside the historical subsection.

#### 2.1.1 Historical perspective

Follow the ARE (1954) and MSRE (1965–1969) with the single-fluid MSBR design
documented in 1971. Preserve the reviewed account of the experiments, their
moderators and operating experience. Distinguish the proposed breeder power
reactor from the experimental reactors. Explain breeding briefly where it first
appears. TMSR-LF1 belongs in the contemporary subsection.

**Source roles:** `Bettis1957` and `Haubenreich1970` for the experiments;
`Robertson1971MSBR` for the specific 1971 design study and `IAEA2023MSR`, p. 48,
for the MSBR zoning and influence on later concepts. Close with a short bridge
from the early programmes to renewed interest in low-carbon energy, efficient
heat production, safety and fuel use, supported by `NooriKalkhoran2026MSR`.
The broader energy-policy discussion remains in Chapter 1.

**Visual:** the MSBR schematic illustrates fuel passages through graphite. Its
two zones are described from the report, not claimed to be identifiable in the
schematic.

#### 2.1.2 Advantages and challenges

Give advantages and challenges approximately equal space: two short paragraphs
each. Explain the appeal of high-temperature heat at low pressure, temperature
feedback and flexible fuel use. Then introduce the broad needs for reliable
components, safe fuel handling, operating experience and validated models.
Use `IAEA2023MSR`, pp. 14–23, and `NooriKalkhoran2026MSR`, Section 4.7.

Keep the discussion qualitative and accessible for a thesis in sensitivity
analysis. Avoid detailed chemistry, material-degradation mechanisms and fuel
processing schemes. Advantages and challenges are a subsection in their own
right; do not nest them and the design comparison under an empty parent heading.

#### 2.1.3 Contemporary reactor concepts

Open with TMSR-LF1 as a modern experimental continuation of the moderated
circulating-fuel family, preserving its distinction from the MSRE's operation
with externally supplied uranium-233.
Use `IAEA2023MSR`, pp. 88–90, and `SINAP2025ThoriumConversion` for the design
and reported conversion experiments.

Compare seven power-reactor concepts in a compact table, then develop the
comparisons in connected prose. Selection follows architectural coverage,
relevance to the thesis and available technical evidence:

- IMSR and Saltfoss seaMSR-100: contemporary thermal-spectrum proposals;
- Moltex SSR-W and Thorizon One: fuel confined to pins or cartridges;
- TerraPower MCFR and CEA–Orano ARAMIS-P: circulating chloride fuel, with
  different fuel-cycle and development objectives;
- Stellaria Stellarium: a chloride-fuel proposal using natural convection.

Keep only a few simple links between the designs and the preceding overview:
replacement and component lifetime (IMSR and Thorizon), fuel supply (Saltfoss),
fuel confinement (Moltex), fuel use (MCFR and ARAMIS-P), and circulation
(Stellarium). Avoid turning each description into a technical assessment.
Distinguish proposed benefits from demonstrated performance.
Thorizon's cartridges each contain a pump and heat exchanger; they are not
equivalent to Moltex fuel pins. Use the Moltex figure to explain the distinction
between fuel and coolant domains, then narrow to the open homogeneous core.
The evidence and limits of this comparison are recorded in
[msr_design_tradeoffs_sources.md](msr_design_tradeoffs_sources.md).

**Source checks, updated 17 September 2026:**

| Source | Use in the comparison |
| --- | --- |
| [Stellaria concept description](https://www.stellaria.fr/en/offre/) | Chloride liquid-fuel concept with natural convection; no numerical performance claims from this page |
| [Thorizon FR26 paper, May 2026](https://conferences.iaea.org/event/436/contributions/41090/attachments/22709/39433/FR26-696.pdf) | Full paper checked: Sections 5.1 and 5.3 support individual primary circuits and replacement; the manuscript keeps this architectural distinction without developing the processing scheme |
| [Moltex presentation, 4 October 2024](https://www.moltexenergy.com/wp-content/uploads/Moltex-G4SR-Wasteburning-performance-of-the-Moltex-SSR-W%E2%80%8B.pdf) | Slide 5 specifies fast spectrum and fuel salt confined to pins |
| `IAEA2023MSR`, p. 73, and [Terrestrial Energy's technology description](https://terrestrialenergy.com/technology/) | IMSR fluoride fuel, thermal spectrum, graphite moderator and replacement of the integral primary unit |
| [TerraPower 2024 technology overview](https://www.terrapower.com/downloads/TP_MCFR_Technology.pdf) | MCFR chloride fuel/coolant and the purpose of the associated MCRE; no claimed deployment date or demonstrated performance |
| [Pascal et al., 2026](https://doi.org/10.1016/j.nucengdes.2025.114681) | Publisher abstract and highlights support the ARAMIS-P plutonium-conversion objective, 300 MW(th) design and six loops; full paper not inspected |
| [Saltfoss current reactor description](https://www.saltfoss.com/reactor) | seaMSR-100 thermal spectrum, low-enriched uranium in fluoride salt and floating deployment; do not transfer internal-layout details from older CMSR descriptions without checking |

The [ARAMIS-P multiphysics study](https://doi.org/10.1016/j.nucengdes.2025.114565)
is a candidate for the later modelling comparison; its full text still needs to
be reviewed for that use.

**Revision, 15 September 2026:** remove NAAREA from this selection of contemporary
developers. The [Versailles court decision of 30 June 2026](https://justice.pappers.fr/decision/965c0095afbe49ce011800428279c9d251ef9ced)
records insolvency proceedings and a plan to transfer the assets and activities.
This editorial removal makes no claim that the reactor concept was technically
disproved or that its intellectual property ceased to exist.

#### 2.1.4 The MSFR reference configuration

Introduce the chosen homogeneous core first: a connected active volume occupied
by fuel salt, without a moderator lattice or fuel assemblies dividing it into
channels. Homogeneous describes the material arrangement, not uniform velocity,
temperature or flux.

Keep the spectrum and fuel-cycle motivation to one focused paragraph. Connect
the reference MSFR's thorium–uranium breeding objective to its moderator-free
fluoride fuel, then relate harder spectra to the plutonium-cycle interests of
the preceding chloride concepts. Retain the distinction between fluoride and
chloride spectra and the possibility of thermal breeding without developing a
separate account of protactinium extraction or fuel processing.

Describe the reference MSFR's 3 GW(th) design, central cavity and surrounding
pumps and heat exchangers. End with the physical significance of the connected
fuel circuit and the flow allowed by an open cavity.

**Source roles:** `KrepelRagusa2024`, pp. 88–89 and 122–123, for material
arrangement, spectra and fuel-cycle motivation; `IAEA2023MSR`, pp. 269–270,
for the reference MSFR. The MSFR schematic is Fig. 107, p. 270, in that report.
All figure extraction records remain in `figures/background/`. The existing GIF
figure about the reactor and uses of its heat remains available for Chapter 1.

#### 2.1.5 Consequences for the physical model

Explain why a core-scale cavity permits cross-stream circulation, recirculation
and mixing that an imposed one-dimensional channel velocity cannot resolve.
Heat is generated in the moving liquid, and the same flow redistributes delayed
neutron and decay-heat precursors. Local temperature then changes nuclear data.
These dependencies motivate spatial mass, momentum, energy and species balances.

Keep this subsection focused on the physical couplings. Constitutive assumptions,
turbulence closures and dimensional reductions belong with the governing equations
and the later comparison of modelling approaches. Avoid repeating the spatial-flow
argument or previewing the thesis's 1D and 2D examples here.

Retain the GIF annual-report request for improved neutronic and thermal-hydraulic
models and tools (`GIF2024AnnualReport`, printed p. 20 / PDF page 22) as support
for this concrete modelling need. Use `KrepelRagusa2024`, pp. 144–145, for the
coupling and the connection between architecture and spatial modelling.

End with the GIF statement, without a further preview of the equations or later
chapters. Section 2.2 introduces the circulating-fuel balances directly, defining
each quantity as it becomes necessary; there is no intervening solid-fuel primer.

### 2.2 Coupled physics of circulating-fuel reactors

**Revision, 16 September 2026: division of material across Chapters 2--5.**
Chapter 2 owns the physical explanations, constitutive laws, density feedback,
precursor and heat transport, criticality convention and general coupling diagram.
Chapters 3--5 refer back to these foundations and retain the equations, notation
reminders and assumptions needed for their own derivations. Chapter 3 states the
source, criticality, Stokes and Navier--Stokes sensitivity problems; Chapter 4
specialises the balances to a periodic loop with prescribed velocity and transported
decay heat; Chapter 5 selects the stationary core equations, density-only feedback
and local fission heating before specifying the cavity benchmark. Model-specific
data, boundary conditions, numerical methods and adjoint derivations remain in
their application chapters. The shared density-feedback laws and core coupling
figure have been moved from Chapter 5 into Section 2.2.5.

**Diffusion notation, 17 September 2026.** Use \(D^{\mathrm n}\) for the
one-speed neutron diffusion coefficient, \(D^g\) for its multigroup counterpart,
and \(D\) for the common effective diffusivity of DNP and DHP groups within a
given medium. The neutron coefficients have units of length; precursor
diffusivity has units of area per time. Equal precursor diffusivities are a
modelling assumption, motivated when turbulent mixing dominates molecular
transport. `Fiorina2014Transient`, Section 3.2, uses the same turbulent Schmidt
number (0.85) for DNP transport and the decay-heat groups in its Eq. (1).
This motivation does not make the laminar cavity benchmark a turbulent model.

#### 2.2.1 Neutron balance and the diffusion approximation — about 2 pages

Introduce neutron population, scalar flux, microscopic/macroscopic cross-sections,
reaction rates, absorption, scattering, fission and leakage. Develop the neutron
balance and explain the diffusion closure and its limitations. Introduce energy
groups and the roles of prompt and delayed sources.

Use Reuss, especially Chapters 2–5 and 10. Reuse the existing `neutronics.tex`
explanations. Diffusion is an approximation to neutron transport, not a
consequence of the salt being liquid or the core being homogeneous. Detailed
transport expansions and group-constant production procedures remain references.

#### 2.2.2 Delayed-neutron precursor transport — about 2 pages

Introduce production, decay and transport together:

\[
\partial_t c_i+\nabla\cdot(u c_i)
-\nabla\cdot(D\nabla c_i)+\lambda_i c_i
=\beta_i\mathcal Q_f(\phi).
\]

Define the effective-group concentration convention so that `lambda_i c_i` is
a neutron emission rate density. Distinguish species diffusivity from neutron
diffusion coefficients, and molecular diffusion from an effective mixing closure.
Explain precursor return through the fuel circuit and the role of residence time
relative to decay time. A core-only calculation needs justified inlet data or a
model of the external circuit; setting inlet precursors to zero is an assumption.

Explain why transport changes both the number and spatial distribution of
neutrons emitted in the core. Introduce the role of neutron importance
qualitatively, without deriving the adjoint-weighted delayed fraction here.
Use `Aufiero2014BetaEff` for that link and `KrepelRagusa2024` for the balances.

Present the **immobile-fuel limit here**, by suppressing both advection and
species diffusion/mixing. The precursor balance then becomes local production
and decay. In a stationary state, production and decay balance locally and the
decay constants disappear from the neutron source. With circulating fuel, that
local cancellation generally does not hold.

This is a limit of the neutron–precursor model. Recovering a complete solid-fuel
reactor also requires solid heat conduction and a separate coolant domain.

#### 2.2.3 Mass and momentum conservation — about 1.5 pages

Introduce mass conservation, the fluid velocity and pressure, and Newtonian
stress. Explain the assumptions leading to incompressible Navier–Stokes and the
physical meanings of inertia, pressure, viscosity and body force. Discuss basic
velocity/traction conditions and the pressure reference briefly.

Use `Bird2007TransportPhenomena`, Chapters 1 and 3; reuse the corresponding
parts of `thermal_hydraulics.tex`. Steady flow retains convective inertia; the
Stokes limit requires an additional approximation. The variational machinery
and pressure-gauge implementation remain in the later chapters.

#### 2.2.4 Heat generation, transport and delayed release — about 1.5 pages

Derive the temperature balance from energy conservation, under explicit
constant-property and negligible pressure-work/viscous-heating assumptions:

\[
\rho c_p(\partial_t T+u\cdot\nabla T)
-\nabla\cdot(k\nabla T)=q_{\mathrm{heat}}-s.
\]

Distinguish energy attributed to fission from heat deposited locally. Introduce
transported decay-heat groups using the Chapter 4 energy-inventory convention:

\[
\partial_t d_i+\nabla\cdot(u d_i)-\nabla\cdot(D\nabla d_i)
+\lambda_i^h d_i=\beta_i^h p_{\mathrm{fis}},
\qquad
q_{\mathrm{heat}}=(1-\textstyle\sum_i\beta_i^h)p_{\mathrm{fis}}
+\textstyle\sum_i\lambda_i^h d_i.
\]

Explain the group convention and units rather than presenting all decay chains.
Describe thermal boundary data and a simplified volumetric heat exchanger. State
that Chapter 4 retains delayed heat transport, while the cavity models identify
the heat source with local fission power.

Use Bird, Chapters 9 and 11, and `KrepelRagusa2024`. Cite specific coupled-MSR
implementations where they support a modelling choice; inspect their relevant
passages before drafting rather than accumulating references.

#### 2.2.5 Temperature feedback and closure assumptions — about 1 page

Develop the dependencies between neutron flux, fission power, temperature,
velocity and precursor distributions. Separate nuclear-data temperature effects
from material-density effects. Explain the Boussinesq approximation and its
small relative-density-change condition. The density-only nuclear feedback used
in the cavity benchmark is a further modelling choice, not a consequence of
Boussinesq.

Use Reynolds and thermal Péclet numbers to interpret the dominant mechanisms.
Explain the extra fluxes in averaged turbulent balances without presenting a
catalogue of turbulence models. Reuse `feedback.tex`, supported by Reuss,
Chapter 13, and Bird, Chapters 5, 11 and 13.

#### 2.2.6 Stationary calculations, criticality and power — about 2 pages

Distinguish physical transient equations, stationary fixed-source calculations,
a criticality eigenproblem and a power-normalised coupled state. A nonzero,
source-free physical stationary neutron population requires criticality.
The eigenproblem introduces a separate scaling of fission production to assess
a given configuration:

\[
A\varphi=\frac{1}{k_{\mathrm{eff}}}F\varphi,
\qquad
\int_\Omega p_{\mathrm{fis}}\,\mathrm{d}x=P_{\mathrm{fis}}.
\]

Here the state includes fluxes and precursors. Scale both prompt fission and
precursor production consistently by `1/k_eff`, following the later chapters.
Do not insert this scaling into the original physical transient balance.

Explain reactivity, eigenvector amplitude and power normalisation. With feedback,
prescribed power helps determine the coupled state and does not impose
`k_eff = 1`. Allowing power or a control parameter to adjust defines another
perturbation problem. Reuse the conceptual distinctions in `criticality.tex`,
but construct the circulating-fuel eigenproblem directly. Use Reuss and
`Perko2013`; leave adjoint normalisation multipliers and solvability to Chapters
3 and 4.

### 2.3 Numerical approaches and published MSR codes

**Agreed scope, 18 September 2026:** the numerical, code-focused counterpart of
Section 2.2. Illustrate its coupled calculations through a small selection of
published implementations. For each example, explain the neutron and flow/heat
models, their numerical solution and coupling, and an actual calculation reported
in the paper. The comparison must not be organised around DNP transport.

Use Chapter 2 of Caprais's 2025 PhD thesis (printed pp. 31–43, especially Tables
2.1–2.2 **and margin note 2.8 on TFM**) for bibliographic discovery, alongside
the original code papers. Do not import its precursor-centred taxonomy. The
expanded inventory and reading status are recorded in the source notes below.

**Classification proposed for discussion:** distinguish neutron representation
(point kinetics, diffusion/SP3, angular transport, direct Monte Carlo, and
precomputed transport-response matrices such as TFM), flow/heat representation
(system models, CFD, multiscale) and numerical coupling. Apply these attributes
to the published calculations, since one platform can support several models.
Keep shared-framework versus external-code architecture separate from
monolithic versus partitioned solution. Use the reported calculation objective
to explain each choice. A compact comparison table can carry these attributes
while the prose develops a few representative contrasts.
Include foamForNuclear in the source search and check its published MSR
applications and relationship to earlier OpenFOAM-based tools.

The standalone verification subsection is removed. The CNRS benchmark paper
remains useful for its descriptions of participating codes; detailed benchmark
specifications and results remain in Chapter 5. Settle the subsection structure
after reviewing the selected sources in
[section23_code_sources.md](section23_code_sources.md).

**First draft, 18 September 2026:** now included through
`chapters/background/sections/numerical_models.tex`. A comparison table precedes
three subsections: spatial diffusion and transport calculations; Monte Carlo
coupled to thermal hydraulics; and reduced neutron models for transient
calculations. The latter distinguishes SEALION's prescribed power shape from
TFM's regional neutron kinetics. The draft includes foamForNuclear and the
published MSRE application, and keeps verification and geometric optimisation
out of this section. The nominal three-page budget remains a review target.

### 2.4 Sensitivity methods and their applications

**First draft, 21 September 2026:** implemented in
`chapters/background/sections/sensitivity.tex` and its four subsection files.
It includes the EDF-linked geometric-design example, a compact tangent/adjoint
derivation and cost table, and an original diagram of the continuous/discrete
routes. The Perkó and Jeong comparison was checked against the supplied full
papers. Source locations and qualifications are recorded in
[section24_sources.md](section24_sources.md). Chapter 3 is unchanged.

#### Opening example: from a design objective to a sensitivity problem

**Agreed placement, 18 September 2026:** move the developed geometric-optimisation
example from the former Section 2.3.3 to the opening of Section 2.4. Include it in
the length allocated to the introductory sensitivity discussion below.

Use geometric optimisation of a reactor core as the engineering bridge. Define
a response, admissible geometry changes and constraints, then explain why
objective and constraint derivatives are needed to choose a design change.

Keep the documented EDF R&D connection through
[Schmitt et al. (2014)](https://sna-and-mc-2013-proceedings.edpsciences.org/articles/snamc/abs/2014/01/snamc2013_02206/snamc2013_02206.html),
key `schmitt_shape_2014`: shape optimisation of a sodium-cooled reactor with a
sodium-reactivity response and criticality/power-distribution requirements.
Geometry is the design variable; the sodium-density perturbation defines the
response. A research demonstration is not evidence of routine industrial use.

Move from one geometric parameter to a displacement field with many degrees of
freedom. Explain why geometry can change neutron leakage, flow, heat transport
and precursor distribution in an MSR. All these induced state changes enter the
response derivative. Chapter 4's core-length derivative is a demonstrated link;
the cavity studies are not an industrial shape-optimisation campaign.

The old circulation sample remains an archived prose-style example. It is not
the preferred central application and should not be inserted into the new plan.
Defer changes to Chapter 3's existing example until the agreed later editing pass.

#### 2.4.1 Responses, parameters and the purpose of sensitivity analysis — about 1.5 pages

**Reader outcome:** distinguish the purpose of a study from its local/global
scope and from the method used to compute the result.

Introduce a model response and inputs through the geometric-design example, then
broaden to geometry, nuclear data, thermophysical properties and boundary data.
Distinguish controllable operating/design quantities from uncertain properties.
Examples from design optimisation, parameter estimation and reactor S&U should
each explain what the sensitivity enables.

Use the manuscript's distinction between a response of parameters and state and
the response after solving the state problem:

\[
\mathcal J(\alpha)=J(\alpha,y_\alpha).
\]

Explain local derivatives at a specified operating point and global measures
over a specified domain or probability distribution. Introduce screening and
variance-based indices through their purposes, using [Morris (1991)](https://doi.org/10.1080/00401706.1991.10484804)
and [Sobol' (2001)](https://www.sciencedirect.com/science/article/pii/S0378475400002706)
as anchors. Both are now cited in the first draft. Avoid an
exhaustive taxonomy of global algorithms.

Explain that uncertainty propagation additionally needs information about input
uncertainties and their dependence. A large derivative alone does not identify
the largest uncertainty contribution. Local analysis allows a nonlinear,
fully coupled baseline model; it does not imply frozen feedback.

Discuss dimensional and normalised coefficients. A relative coefficient divided
by a zero response is undefined; reactivity at criticality is a relevant example.
Use an absolute reactivity derivative or a well-defined alternative there.

**Transition:** the same local derivative can be computed in several ways.

#### 2.4.2 Finite differences, direct sensitivities and adjoints — about 2 pages

**Reader outcome:** understand what each method calculates and how its main cost
depends on the numbers of inputs and responses.

| Method | Explanation to develop | Main cost and limitation |
| --- | --- | --- |
| Finite differences | Perturb an input, solve the coupled model again and compare the response | Perturbed solves per input; perturbation size, cancellation and solver error |
| Direct/tangent sensitivity | Differentiate the state equations and solve for the state derivative | Typically one linearised solve per input direction |
| Adjoint sensitivity | Solve a response-dependent adjoint and evaluate parameter contributions | Typically one adjoint solve per scalar response; parameter derivatives and gradient assembly still cost work |

Define direct/tangent sensitivity distinctly from rerunning the direct model.
Give finite differences a constructive role as a derivative check, including a
range of perturbation sizes and adequately converged baseline/perturbed solves.
Explain adjoint variables as weights for the influence of residual/source
perturbations on a chosen response. One small linear-algebra example is enough;
the general Lagrangian derivation belongs to Chapter 3.

**Source role:** [Giles and Pierce (2000)](https://people.maths.ox.ac.uk/gilesm/files/ftc00.pdf)
for the direct–adjoint relationship and its engineering interpretation.

**Transition:** the equations being differentiated may be continuous equations
or their discrete numerical representation.

#### 2.4.3 Continuous and discrete adjoints — about 1.5 pages

**Reader outcome:** understand the order of differentiation and discretisation
and what derivative each implementation aims to calculate.

Show the two routes in a small diagram: derive the adjoint of the continuous
model and discretise it; or discretise the model and differentiate the algebraic
residual. State the role of boundary conditions, stabilisation, objective
discretisation and solver convergence. Under suitable consistency, regularity
and convergence conditions the routes can approach the same limit; they need
not give the same gradient on a finite mesh.

Introduce automatic differentiation as a means of evaluating derivatives that
can support tangent or adjoint implementations. Distinguish differentiation of
converged residual equations from differentiation of a finite solver iteration
sequence, without expanding into a software survey.

**Source role:** Giles and Pierce; consider one focused AD reference after
checking the existing `Gangl2021` entry. Explain the distinction sufficiently
to prepare Chapter 6's treatment of SUPG, without reproducing its implementation.

**Transition:** reactor physics brings a long adjoint tradition together with
criticality constraints and multiphysics feedback.

#### 2.4.4 Reactor-physics and coupled-MSR applications — about 2.5 pages

**Expanded draft, 21 September 2026:** recovered the geometric-sensitivity,
depletion and code-chain references from the published 1D paper. Added
Stripling and Gilli (2013), coupled-transient adjoints from Maldonado and
Perfetti (2026), and global MSR studies by Cervi et al. (2022) and Liu et al.
(2025). These broaden the context around the detailed Perkó/Jeong comparison.
Evidence and access limits are recorded in
[section24_additional_sources.md](section24_additional_sources.md). Jeong's
2019 thesis and `msrAdjointFoam` remain a priority for full-text checking before
any claim about the absence of earlier spatial coupled-MSR adjoints.

**Reader outcome:** place the thesis within existing adjoint formulations and
identify the specific comparisons needed to assess its contribution.

Move from classical eigenvalue perturbations to more general flux responses and
GPT, using `Gandini1987` as a synthesis. Connect this to the general nonlinear
and augmented-system sensitivity framework associated with `Cacuci2003`.
Explain the relationships between the formulations; publication date alone is
not an argument for replacing a method.

Then examine two close precedents. Perkó treats coupled criticality with thermal
and fission-product feedback and distinguishes different ways of constraining a
perturbation. Jeong treats a circulating-fuel 1D MSR with delayed-neutron and
decay-heat groups and several response types. Their presence makes a general
claim to the first coupled MSR adjoint inappropriate.

The comparison below records the full-text checks used for the first draft.

| Work | Model and response scope | Findings and limits |
| --- | --- | --- |
| [Perkó et al. (2013)](https://www.janleenkloosterman.nl/papers/perko1301.pdf) | Coupled criticality; 1D slab application with thermal and fission-product feedback; eigenvalue, power and control-parameter perturbation viewpoints | Explicit fixed-power, fixed-criticality and combined constraints. Analytic operator adjoints, later discretised. Analytic and perturbed-solution checks. No flow equation or demonstrated shape derivatives in the slab applications. |
| [Jeong et al. (2020)](https://onlinelibrary.wiley.com/doi/abs/10.1002/er.5195) | Stationary 1D circulating-fuel MSR; several responses; 39 parameters including delayed-neutron/decay-heat data and temperature dependencies | Differential adjoints followed by finite-difference discretisation; prescribed mass flux, no momentum equation. Reference-state power normalisation, but no explicit differentiated power constraint or eigenvalue sensitivity in the displayed sensitivity system. No demonstrated geometric derivative. |
| This thesis, Chapter 4 | Periodic 1D loop; prescribed constant velocity; neutron/DNP, decay-heat and temperature fields; eigenvalue-dependent response | Use the current equations and verified results for the comparison; distinguish scope from originality |
| This thesis, Chapters 5–6 | Spatial finite-element model with calculated flow, DNP transport and temperature feedback; cavity benchmark; eigenvalue-dependent response | State the continuous-adjoint interpretation of the stabilised implementation and the limits of its finite-difference agreement |

For the final working comparison, use the same axes for every study: domain and
physical closures; state variables; response; power/criticality constraints;
adjoint formulation and normalisation; scalar, field and geometric parameters;
solution strategy; and verification evidence. Read the relevant full-text
sections before extending the comparison. No speedup or error figure should
be compared without its calculation conditions.

**Transition:** draw the model and method choices supported by this comparison.

### 2.5 Model and methodological choices

**First draft, 21 September 2026:** implemented in
`chapters/background/sections/choices.tex` as three short paragraphs. It connects
the stationary coupled models and prescribed-power condition to local adjoint
sensitivities, then introduces the continuous variational tools of Chapter 3.
The methodological conclusion formerly at the end of Section 2.4 is incorporated
here to avoid repeating it. Objectives and contributions remain in Chapter 1.

**Reader outcome:** understand how the physical mechanisms and literature
discussed in this chapter motivate the chosen modelling and sensitivity approach.

Close in two or three paragraphs. Connect the need for spatial precursor and
thermal feedback to the stationary coupled deterministic model; explain why
local adjoint sensitivities are useful for the selected class of responses and
parameters; and identify the need to make coupling and normalisation explicit
in the formulation. Distinguish the continuous model from its numerical
realisation and motivate the variational tools introduced in Chapter 3.

The full statement of objectives, contributions, demonstrated scope and chapter
organisation belongs in Chapter 1. Keep the detailed prior-work comparison in
Section 2.4.4, where it supplies the evidence for that introduction.

## Writing and integration notes

When drafting Chapter 1, preserve the distinction between the general
formulation and the demonstrated applications: the coupled numerical responses
currently depend on the eigenvalue, and the spatial benchmark is two-dimensional.
The direct-model verification in Chapter 5 establishes the numerical basis for
Chapter 6. Geometric optimisation motivates the work; the thesis demonstrates
sensitivity calculations rather than an entire industrial optimisation process.

Each passage should establish a physical or methodological point, develop its
reasoning and connect it to the next point. Attach citations to the claims they
support. Give individual studies sustained attention in the comparison where
their assumptions and results matter. Use plain explanatory English and avoid
repeated lists of what a section will cover.

Write one generic equation where it helps the reader, explain its terms and
state its assumptions. Chapters 4 and 5 can then specialise it to their domains,
coefficients and boundary conditions. Preserve their self-contained model
definitions, while checking for repeated introductory explanations during the
final integration pass.

Useful material in the older drafts includes the response-oriented model choices
and circuit-closure discussion in `msr_models.tex`, and selected positioning
material in `msrs.tex`. Reassess each passage against the present argument before
reusing it. The full old taxonomy would exceed the intended scope here.

### Reference readiness

The sample cites three existing entries in `bibliography/references.bib`:

| Key | Claim supported in the sample | Evidence checked for this draft |
| --- | --- | --- |
| `Aufiero2014BetaEff` | Precursor circulation and spatial neutron importance | Publisher abstract/section summaries and indexed original-paper excerpts; DOI `10.1016/j.anucene.2013.10.015` |
| `Fiorina2014Transient` | Coupled flow, temperature and neutron-field modelling | [Publisher record](https://www.sciencedirect.com/science/article/pii/S0306454913004118) and original-paper abstract; DOI `10.1016/j.anucene.2013.08.003` |
| `Perko2013` | Different constraints define different coupled criticality perturbations | Original paper, abstract and Section II; DOI `10.13182/NSE12-18` |

The operational scenario and its local derivative are an illustrative
construction. They are not reported pump-test results from these papers.

Further reference work belongs with the corresponding section drafts: retain
the selected Reuss and Bird textbook passages; inspect the proposed model
examples; read Jeong's full derivation; and
complete the recent literature comparison before fixing the contribution claims.
This is a targeted foundation for drafting, not a completed systematic search.

The following pre-existing bibliography issues remain a separate integration
task; do not silently change their meaning while drafting Section 2.1:

- Both active databases define `Tiberga2020`, but the entries describe different
  papers. The benchmark is DOI `10.1016/j.anucene.2020.107428` in `references.bib`;
  the discontinuous-Galerkin solver is DOI `10.1016/j.pnucene.2020.103427` in
  `msr1D.bib`. They need distinct keys and an audit of their uses.
- `Giles2000` has the suffix `/METRICS` in both DOI fields. The verified DOI is
  `10.1023/A:1011430410075`.
- `Fiorina2014Transient` and `Fiorina2014` identify the same work under different
  keys. Several other keys, including `Perko2013`, repeat across the active
  databases. Reconcile these when integrating the chapter; do not load the
  archived draft bibliography in addition to them.
- Morris and Sobol' will need bibliography entries if retained. `Cacuci2003`
  should also be checked as a book entry rather than the current article type.

The sample preview loads only the active `references.bib`, which contains all
three cited works under unique keys. No bibliography edits are required for
this isolated preview.

### Reviewing the sample

The existing sample was written for the first version of Section 2.3.5, after
the precursor and thermal balances. In the revised plan the engineering bridge
is Section 2.3.3. Following the discussion of 8 September,
geometric optimisation is the preferred replacement example. The circulation
passage remains available to judge prose style; its PDF has not been rewritten
to present the new example.

Source: [chapter2_transition_sample.tex](chapter2_transition_sample.tex).
Standalone wrapper: [chapter2_sample_preview.tex](chapter2_sample_preview.tex).

Build from the repository root using the existing project driver:

```bash
python tools/thesis_build.py pdf --root drafts/literature_review/chapter2_sample_preview.tex
```

The preview PDF is written to `chapter2_sample_preview.pdf` at the repository
root; auxiliary files remain under `build/latex/`. The wrapper uses the thesis's
12-point book layout, margins, fonts and alphabetical BibLaTeX style. It sets
the sample's proposed section number without including it in `main.tex`.


## Draft status and next integration pass — 15 September 2026

Sections 2.1 and 2.2 are integrated into `chapters/background/main.tex`.
Section 2.1 uses `sections/context.tex` and its subsection files. Section 2.2
reworks the original physics draft into the circulating-fuel formulation, using
`sections/reactor_physics.tex` and the following files:

| File in `sections/reactor_physics/` | Role in Section 2.2 |
| --- | --- |
| `neutronics.tex` | 2.2.1, physical time-dependent multigroup balance and diffusion assumptions |
| `precursors.tex` | 2.2.2, transport, residence time, circuit return and immobile-fuel limit |
| `thermal_hydraulics.tex` | 2.2.3, mass and momentum balances |
| `heat.tex` | 2.2.4, fission power, heat balance and transported decay-heat inventories |
| `feedback.tex` | 2.2.5, fluid closures and nuclear-data feedback |
| `criticality.tex` | 2.2.6, compound eigenproblem and prescribed-power coupled state |

The transient balances contain no artificial multiplication-factor scaling.
The stationary eigenproblem scales both prompt production and DNP production;
decay heat follows the fission-power convention of Chapter 4. Setting both
velocity and species diffusivity to zero recovers immobile precursor balances.
The nuclear-data feedback model remains distinct from the Boussinesq fluid model.

Source checks for the additional physics passages:

- `KrepelRagusa2024`, pp. 151–156: general balances and omitted phase/chemistry
  terms, checked in the supplied PDF.
- `Aufiero2014BetaEff`: precursor mixing and spatial neutron importance,
  checked against the publisher text and the institutional manuscript.
- `Fiorina2014Transient`, Section 3.2: transported decay-heat groups, checked
  in the institutional manuscript. Its power-density group variable differs
  from the energy-inventory convention used here and in Chapter 4.
- `Perko2013`: coupled criticality and the distinction between prescribed-power
  and critical operating-state constraints.

The next drafting pass is Section 2.3, on modelling choices and evidence.
Generated previews and build artifacts remain ignored; the manuscript sources,
figures and extraction records are versioned.

Validation on 15 September 2026: the full manuscript builds with
`python tools/thesis_build.py pdf`. Section 2.2 occupies printed pages 6–15,
with 24 numbered equations; all its pages and the added figures were rendered
and inspected. Citations and cross-references resolve. The baseline's nine
overfull-box warnings and seventeen Biber warnings are unchanged, with no
overfull boxes in the new physics section.
