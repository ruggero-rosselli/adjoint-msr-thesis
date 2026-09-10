# Chapter 2: physical foundations and sensitivity analysis of molten salt reactors

Narrative skeleton for discussion, 8 September 2026. The section titles, lengths
and allocation of material are working choices. This document and the accompanying
sample are outside the active manuscript.

## Reading progression and scope

The chapter introduces a liquid-fuel reactor, develops the equations needed to
describe it, explains the consequences of coupling those equations, and motivates
the calculation of sensitivities. Literature supports this progression and then
provides the basis for a focused comparison with previous coupled-adjoint work.

The provisional reader is comfortable with engineering mathematics and PDEs but
has limited reactor-physics knowledge. Explain physical quantities before using
them in equations. Introduce the meaning and usefulness of an adjoint here;
Chapter 3 develops its mathematical construction.

Chapter 1 states the motivation, objectives, contributions and manuscript
organisation. Chapter 2 develops the physical foundations and the detailed
literature comparison behind those statements. Its closing section synthesises
the resulting model and method choices.

The working budget is about **25 pages**, including equations and figures and
excluding the bibliography. Treat this as a way to balance the material, with a
few pages of flexibility after drafting.

| Section | Purpose in the argument | Working length |
| --- | --- | ---: |
| 2.1 Molten salt reactors: context and scope | Give the reader a reactor and a reason to study it | 1.5 pages |
| 2.2 Reactor-physics building blocks | Establish the physical balances, approximations and operating conditions | 7 pages |
| 2.3 Coupled models of liquid-fuel reactors | Explain what fuel circulation changes and which models answer which questions | 8 pages |
| 2.4 Sensitivity methods and their applications | Define the sensitivity problem, compare methods and examine the relevant literature | 7.5 pages |
| 2.5 Model and methodological choices | Draw the modelling and sensitivity-method conclusions from the chapter | 0.5 page |

The three main parts remain reactor physics, MSR modelling and sensitivity
analysis. Sections 2.1 and 2.5 provide their opening and closing context.

## Detailed narrative skeleton

### 2.1 Molten salt reactors: context and scope

**Reader outcome:** understand the liquid-fuel configuration considered in the
thesis and why both neutron production and heat transport must be modelled.

Open with a simple description of fuel salt passing through a fission region and
a heat-removal region. Distinguish liquid-fuel MSRs from reactors with solid fuel
cooled by salt. Introduce thermal and fast spectra only to locate the MSFR within
this family; their physical meaning is developed in Section 2.2.

Use a short historical passage to connect the ARE in 1954 and the MSRE's nuclear
operation in 1965–1969 to later development. Describe their role as experimental
experience, without treating them as validation of every subsequent MSR concept.
ORNL's [reactor history](https://www.ornl.gov/ornls-thirteen-nuclear-reactors) and
[MSRE account](https://www.ornl.gov/blog/time-warp-molten-salt-reactor-experiment-alvin-weinbergs-magnum-opus)
support this brief chronology.

Explain the motivations for renewed interest through selected features relevant
to the physical model: high-temperature operation, low operating pressure and
the fuel-cycle possibilities of particular concepts. Pair these with the need
to establish material behaviour, salt properties and coupled reactor behaviour.
Use a dated [GIF overview](https://www.gen-4.org/gif/upload/docs/application/pdf/2024-07/gif_2023_annual_report_2024-07-10_14-51-25_876.pdf)
and the existing `Serp2014` review as starting sources. Keep broader energy-policy
arguments in Chapter 1 and avoid a catalogue of current companies.

**Visual:** a simple conceptual core–pump–heat-exchanger loop, with the salt path
and heat-removal path identified. Reuse it when discussing precursor circulation.

**Transition:** the features just introduced can be described through neutron,
mass, momentum and energy balances. Establish those balances before specialising
them to circulating fuel.

### 2.2 Reactor-physics building blocks

#### 2.2.1 Neutron balance and the diffusion approximation — about 2 pages

**Reader outcome:** recognise the terms of the multigroup diffusion equations
and understand the approximation behind the neutron current.

Develop the explanation in this order: neutron population and scalar flux;
microscopic and macroscopic cross-sections; reaction rates; scattering, capture
and fission; leakage. Introduce neutron energy and the distinction between fast
and thermal spectra where they become necessary to explain cross-sections.

Start from a neutron balance and introduce the diffusion closure

\[
\boldsymbol{J}_g=-D^g\nabla\phi_g.
\]

Explain what information about neutron direction is being approximated. Present
the multigroup balance after the reader understands the single-group terms.
Include prompt fission and the delayed source, with precursor production and
decay explained physically. For this first presentation, the fuel is stationary.

Discuss the conditions favouring diffusion and its limitations near boundaries,
strong heterogeneities and weakly scattering regions. Introduce the physical
meaning of vacuum, reflection and interface conditions. Detailed transport
expansions and group-constant production procedures can be referenced.

**Source role:** `reuss_neutron_2008` supplies the textbook foundation; select
precise chapters/pages when drafting the equations. Higher-order transport and
Monte Carlo reappear as model choices in Section 2.3.3.

**Transition:** a population balance also describes time evolution; different
calculation questions lead to different stationary formulations.

#### 2.2.2 Time dependence, criticality and power — about 1.5 pages

**Reader outcome:** distinguish a transient balance, a stationary fixed-source
calculation, a criticality eigenproblem and a power-normalised coupled state.

Write the time-dependent diffusion and precursor balances. Explain why delayed
neutrons enter even when the thesis ultimately studies stationary states. Then
set the time derivatives to zero and distinguish the externally driven and
source-free cases.

Introduce the multiplication factor through the scaling of fission production,
rather than attributing its appearance solely to setting time derivatives to
zero. At fixed material conditions, a nonzero physical source-free stationary
population requires criticality. The eigenproblem measures that balance for a
given configuration. Introduce reactivity alongside its interpretation.

The compact equations retained for later use are

\[
A\varphi=\frac{1}{k_{\mathrm{eff}}}F\varphi,
\qquad
\int_\Omega p_{\mathrm{fis}}\,\mathrm{d}x=P_{\mathrm{fis}}.
\]

Explain the initially arbitrary eigenvector amplitude and its conversion to an
absolute power distribution. With thermal feedback, this amplitude affects the
temperature and hence the neutron problem. Reserve normalisation multipliers
and adjoint solvability for Chapters 3 and 4.

**Source role:** Reuss for criticality; [Perkó et al. (2013)](https://www.janleenkloosterman.nl/papers/perko1301.pdf)
for the distinction between constraints in coupled criticality calculations.

**Transition:** the absolute power distribution provides the source for the
thermal balance.

#### 2.2.3 Mass, momentum and energy conservation — about 2 pages

**Reader outcome:** understand what determines velocity, pressure and temperature,
and what assumptions lead to the equations used later.

Introduce conservation of mass, Newtonian stress and momentum conservation.
Explain inertia, pressure, viscosity and body forces before writing the
incompressible Navier–Stokes system. Derive the temperature equation from an
energy balance under the stated constant-property assumptions. Give heat
advection, conduction, volumetric generation and removal equal explanatory
attention.

The equation set to explain is

\[
\begin{aligned}
\nabla\cdot u&=0,\\
\rho\bigl(\partial_tu+(u\cdot\nabla)u\bigr)-\nabla\cdot\sigma&=f,
\qquad \sigma=-pI+\mu(\nabla u+\nabla u^\top),\\
\rho c_p\bigl(\partial_tT+u\cdot\nabla T\bigr)
-\nabla\cdot(k_{\mathrm{th}}\nabla T)&=q_{\mathrm{heat}}-s.
\end{aligned}
\]

Here `k_th` distinguishes thermal conductivity from the multiplication factor
during the introduction. Resolve the final notation against the manuscript's
notation table before integration.

Explain imposed flow, no-slip walls, pressure/traction boundaries and thermal
boundary data. Connect a volumetric heat-removal term to a simplified heat
exchanger. Briefly identify the Stokes limit as preparation for Chapter 3.

**Depth:** a compact physical derivation, with a standard fluid/heat-transfer
reference selected before drafting. Weak forms, functional spaces, boundary
multipliers and pressure-gauge implementation belong to the later chapters.

**Transition:** solving these balances requires closure assumptions, and their
coefficients can depend on the temperature being calculated.

#### 2.2.4 Approximations and thermal feedback — about 1.5 pages

**Reader outcome:** recognise that the coupled problem is determined by its
closures and feedback laws as well as by its conservation equations.

Explain incompressibility and the Boussinesq approximation, including the small
density-variation condition and the density retained in buoyancy. Use Reynolds
and thermal Péclet numbers to interpret the balance of terms. Explain briefly
why turbulent flow introduces additional closures; distinguish real-reactor
flow conditions from the laminar benchmark used in the thesis.

Separate temperature effects on microscopic cross-sections from density effects
on macroscopic cross-sections. Introduce the feedback loop from neutron flux to
heat generation, temperature and nuclear data. Its sign and strength depend on
the configuration and feedback law.

**Source role:** `GrayGiorgini1976` for Boussinesq assumptions; Reuss for nuclear
feedback. The density-only benchmark law is introduced as a later specialisation,
not as the only temperature-feedback mechanism in an MSR.

**Transition:** liquid fuel introduces an additional connection because flow
transports the material that produces delayed neutrons and delayed heat.

### 2.3 Coupled models of liquid-fuel reactors

#### 2.3.1 Precursor transport in the fuel circuit — about 2 pages

**Reader outcome:** understand why precursor concentrations become spatial state
variables and why the external circuit can matter to a core calculation.

Return to the loop schematic. Follow a precursor from production to transport
and decay. Extend the earlier balance to

\[
\partial_t c_i+\nabla\cdot(u c_i)
-\nabla\cdot(D_c\nabla c_i)+\lambda_i c_i=S_i.
\]

Define the concentration convention and distinguish molecular diffusion from
effective mixing. Explain core departure, decay in the external circuit and
return of surviving precursors. Setting the time derivative to zero leaves
advection and decay present.

Compare a complete loop with a core-only domain closed by an inlet/return model.
Use the residence time relative to the decay time to interpret the competition.
Explain that the importance of the emission location matters as well as the
number of decays. Introduce effective delayed-neutron fraction only to that
depth; a full derivation would interrupt the progression.

**Source role:** [Aufiero et al. (2014)](https://www.sciencedirect.com/science/article/abs/pii/S0306454913005458)
for circulation and spatial importance; key `Aufiero2014BetaEff`.

**Equation consistency:** when specialising this balance to the thesis's
stationary eigenproblem, scale both prompt production and precursor production
consistently by the eigenvalue. The time-dependent physical balance has no
artificial multiplication-factor scaling.

**Transition:** radioactive material also transports part of the energy released
after fission.

#### 2.3.2 Heat generation and coupled feedback — about 1.5 pages

**Reader outcome:** distinguish the location of fission from the location of heat
release and understand the main dependencies in the coupled state.

Introduce decay-heat groups and their transport using the same balance structure.
Distinguish fission power from the local deposited heat represented by the model:

\[
q_{\mathrm{heat}}
=\left(1-\sum_i\beta_i^h\right)p_{\mathrm{fis}}
+\sum_i\lambda_i^h d_i.
\]

State the local-deposition and effective-group assumptions behind this expression.
Connect neutron flux to precursor and heat production, flow to their transport,
temperature to nuclear data, and buoyancy to flow. Explain feedback with a
physical example before using block-operator notation.

**Visual:** one coupling diagram showing dependencies, with the symbols already
introduced. Choose the location of the explanatory diagram during integration
to avoid repeating the diagrams currently in Chapters 4 and 5.

**Source role:** `Fiorina2014Transient` for coupled spatial modelling and
`Jeong2020` for an example retaining delayed-neutron and decay-heat groups.
Explicitly distinguish Chapter 4's transported decay heat from Chapters 5–6's
fission-heating benchmark model.

**Transition:** the appropriate set of equations and domain depend on the
quantity being calculated.

#### 2.3.3 Models selected for a calculation — about 1.5 pages

**Reader outcome:** connect model choices to a target response and recognise the
position of the thesis's stationary deterministic models.

Use a compact comparison organised by calculation purpose:

| Calculation | Model ingredients to discuss | Main reason to increase detail |
| --- | --- | --- |
| Criticality and power distribution | Multigroup diffusion; transport/Monte Carlo alternatives; nuclear data | Leakage, heterogeneity and spatial reaction rates |
| Circulation effects and kinetics parameters | Spatial precursor transport and circuit closure; reduced residence-time models | Production and decay locations, mixing and precursor return |
| Temperature and flow distribution | Energy balance with prescribed flow, system models or spatial fluid mechanics | Mixing, buoyancy and local temperature structure |
| Transient response | Time-dependent neutronics/kinetics and thermal hydraulics | Time scales and evolving feedback |
| Composition and fuel evolution | Depletion with feed/removal where applicable | Changing inventories and cross-sections |

Treat dimension, physical domain and retained physics as separate choices.
Illustrate the central coupled diffusion/thermal-hydraulics class with one or
two implementations, then mention higher-order alternatives where they address
a specific limitation. The existing `Aufiero2014OpenFOAM` and `Greiner2023`
entries are candidates for that focused comparison; their relevant passages
still need inspection before prose is drafted.

**Boundary:** transient safety, depletion, processing chemistry and plant-scale
analysis locate the thesis's scope. They do not require their own equation
catalogues here.

**Transition:** a model must be assessed before its parameter dependence can be
interpreted with confidence.

#### 2.3.4 Verification and evidence for coupled models — about 1 page

**Reader outcome:** distinguish equation/implementation verification, code
comparisons and experimental validation.

Explain the value of successively enabling physical couplings and comparing
well-defined responses. Introduce the purpose of the CNRS cavity benchmark
without reproducing its geometry, parameters, weak form or results. These belong
to Chapter 5. Separate numerical convergence from agreement between models and
from agreement with measurements.

**Source role:** [Tiberga et al. (2020), benchmark paper](https://research.tudelft.nl/en/publications/results-from-a-multi-physics-numerical-benchmark-for-codes-dedica/),
DOI `10.1016/j.anucene.2020.107428`. The local citation-key conflict is recorded
below. Do not carry forward older blanket claims that MSRs have no experimental
data; identify the configuration and observable for which evidence is available.

**Transition:** after establishing a credible calculation for a design, consider
the derivatives needed to improve that design.

#### 2.3.5 From a reactor-design objective to a sensitivity problem — about 2 pages

**Reader outcome:** understand why the sensitivity of a coupled response requires
all of the state changes induced by an input variation.

**Revised example direction:** geometric optimisation of a reactor core. Start
from an engineering objective, define a response and the admissible design
changes, and show why the next optimisation step needs response and constraint
derivatives with respect to geometry.

Use the existing Chapter 3 reference,
[Schmitt et al. (2014)](https://sna-and-mc-2013-proceedings.edpsciences.org/articles/snamc/abs/2014/01/snamc2013_02206/snamc2013_02206.html),
key `schmitt_shape_2014`, as the documented industrial-research anchor. It includes
EDF R&D and optimises a sodium-cooled core's shape using a sodium-reactivity
response, with criticality and power-distribution requirements. The imposed
sodium-density perturbation defines the response being assessed; geometry is
the design variable. A published demonstration does not establish routine
industrial deployment.

Introduce one geometric parameter, such as a dimension or interface position,
before extending the idea to a displacement field with many degrees of freedom.
Explain that the derivative includes the resulting change in the reactor state.
The large number of possible shape changes then motivates the adjoint cost
argument. Treat objective and constraint derivatives together.

Connect this design task to the additional coupling in an MSR: changing geometry
can alter neutron leakage, flow, heat transport and precursor redistribution.
This is the motivation for coupled geometric sensitivities, not a claim that
the thesis performs complete industrial shape optimisation. Chapter 4's
core-length derivative supplies a concrete link to a demonstrated calculation.
Chapters 5–6 establish and assess the spatial coupled model and adjoint; their
cavity results are not a reactor-shape optimisation campaign.

The [existing circulation sample](chapter2_transition_sample.tex) is retained
as a prose-style reference while this replacement is developed. Its subject is
no longer the preferred central example. Preserve its definition of the
response, reference state and fixed conditions when drafting the new example.

**Transition:** generalise from the design example to the purposes,
scope and computational methods of sensitivity analysis.

### 2.4 Sensitivity methods and their applications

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
as candidate anchors. Neither is yet an active bibliography entry. Avoid an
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

The initial comparison below is deliberately limited to established facts.

| Work | Model and response scope established so far | Points to inspect before writing the detailed comparison |
| --- | --- | --- |
| [Perkó et al. (2013)](https://www.janleenkloosterman.nl/papers/perko1301.pdf) | Coupled criticality; 1D slab application with thermal and fission-product feedback; eigenvalue, power and control-parameter perturbation viewpoints | Exact response constraints, adjoint normalisation, geometric derivatives and verification procedure |
| [Jeong et al. (2020)](https://onlinelibrary.wiley.com/doi/abs/10.1002/er.5195) | Stationary 1D circulating-fuel MSR; several responses; 39 parameters including delayed-neutron/decay-heat data and temperature dependencies | Full-text derivation, continuous/discrete treatment, normalisation, parameter definitions and numerical verification |
| This thesis, Chapter 4 | Periodic 1D loop; prescribed constant velocity; neutron/DNP, decay-heat and temperature fields; eigenvalue-dependent response | Use the current equations and verified results for the comparison; distinguish scope from originality |
| This thesis, Chapters 5–6 | Spatial finite-element model with calculated flow, DNP transport and temperature feedback; cavity benchmark; eigenvalue-dependent response | State the continuous-adjoint interpretation of the stabilised implementation and the limits of its finite-difference agreement |

For the final working comparison, use the same axes for every study: domain and
physical closures; state variables; response; power/criticality constraints;
adjoint formulation and normalisation; scalar, field and geometric parameters;
solution strategy; and verification evidence. Read the relevant full-text
sections before filling the remaining cells. No speedup or error figure should
be compared without its calculation conditions.

**Transition:** draw the model and method choices supported by this comparison.

### 2.5 Model and methodological choices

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

Further reference work belongs with the corresponding section drafts: select
precise textbook passages for the balances; select a standard thermal-hydraulics
source; inspect the proposed model examples; read Jeong's full derivation; and
complete the recent literature comparison before fixing the contribution claims.
This is a targeted foundation for drafting, not a completed systematic search.

Before manuscript integration, reconcile the following existing bibliography
issues:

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
the precursor and thermal balances. Following the discussion of 8 September,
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
