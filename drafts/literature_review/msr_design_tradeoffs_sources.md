# MSR advantages and design choices: evidence notes

Checked 17 September 2026. These notes support the additions to Section 2.1;
they are not additional manuscript prose.

## General discussion

- `IAEA2023MSR`: printed pp. 14–16 discuss potential benefits; pp. 18–20
  discuss materials, chemistry, data and validation; pp. 21–23 discuss
  processing, waste and components. PDF page numbers are ten higher than
  printed numbers.
- `NooriKalkhoran2026MSR`: [2026 review](https://doi.org/10.1016/j.pnucene.2026.106472),
  publisher abstract and introduction for the renewed-interest transition;
  Section 4.7 for the need to demonstrate plant performance and economics.
  Bibliographic metadata checked against the publisher record. This reference
  supports the broad motivation, not additional technical detail.
- `KrepelRagusa2024`: printed p. 89 distinguishes fuel arrangements;
  pp. 104–105 discuss overheating and fission-product behaviour;
  Sections 4.1.3 and 4.1.5 cover fuel properties and fuel-cycle choices.
  The full chapter is available locally at
  `papers/3-s2.0-B9780323993555000185-main.pdf`.

The revised manuscript gives two short paragraphs each to advantages and
challenges, after a historical transition explaining the renewed interest.
Keep the level appropriate to a thesis in sensitivity analysis: high-temperature
heat, low pressure, temperature feedback and flexible fuel use, followed by
general engineering and modelling needs. Detailed chemistry, materials and
processing mechanisms remain background reading.

## Design-specific evidence

| Concept | Primary evidence used | Interpretation and limits |
| --- | --- | --- |
| IMSR | [Developer technology description](https://terrestrialenergy.com/technology/); IAEA, p. 19, on graphite lifetime | Replacement of the integral primary unit addresses component lifetime. This is a design strategy, not evidence that the service life or economics has been demonstrated. |
| Saltfoss seaMSR-100 | [Current reactor description](https://www.saltfoss.com/reactor) | The developer motivates low-enriched uranium by supply-chain availability. No moderator details are transferred from older Seaborg descriptions. |
| Moltex SSR-W | `OSullivan2024SSRW`, slide 5; Křepel–Ragusa, pp. 89 and 104 | Fuel pins keep bulk fuel out of the external coolant circuit and require heat transfer through their walls. This does not establish zero coolant radioactivity or confinement of every fission product. |
| Thorizon One | [Full FR26 paper](https://conferences.iaea.org/event/436/contributions/41090/attachments/22709/39433/FR26-696.pdf), Sections 5.1 and 5.3 | Each replaceable cartridge contains its own primary circuit, pump and heat exchanger. Replacement limits the required component service life. The paper's stronger claims about reducing multiphysics-validation needs are not adopted. |
| TerraPower MCFR | [2024 technology overview](https://www.terrapower.com/downloads/TP_MCFR_Technology.pdf), p. 1 | The developer connects the fast spectrum to avoiding continuous on-line reprocessing. This is not generalised to all fast concepts or used to imply that every thermal MSR requires continuous processing. |
| ARAMIS-P | [Publisher abstract and highlights](https://doi.org/10.1016/j.nucengdes.2025.114681) | They support conversion of plutonium of different isotopic qualities within a reprocessing facility, 300 MW(th) and six loops. The full article was not inspected; no processing frequency or demonstrated waste reduction is inferred. |
| Stellarium | [Official concept description](https://www.stellaria.fr/en/offre/) | Chloride fuel and natural convection are stated design choices. Dependence on buoyancy and hydraulic resistance is a physical inference, not evidence of adequate cooling under every condition. |

## Bibliography changes

The Thorizon paper was downloaded to the ignored build directory and read in
full. Its title page identifies Sander de Groot, Antoine Claisse and the Thorizon
Technical Team as authors. The existing `DeGroot2026Thorizon` key now refers to
this paper rather than the conference abstract. The new keys introduced during
this discussion are `TerrestrialIMSRTechnology` and `NooriKalkhoran2026MSR`.
