# Contemporary MSR design features: source check (25 September 2026)

Scope: the seven concepts in `tab:background-msr-designs` and their accompanying paragraphs in `chapters/background/sections/context/designs.tex`. These are features of the published designs, not demonstrated plant performance.

| Concept | Evidence checked | Result |
| --- | --- | --- |
| IMSR | IAEA TRS 489, pp. 255–256; developer annual report, pp. 23–26 | Confirmed spectrum, salt and integral arrangement. Made replacement of the whole core unit explicit; cited the existing technical report instead of the now sparse technology webpage. |
| seaMSR-100 | Saltfoss reactor/platform pages; Seaborg fuel-change announcement | Confirmed fluoride fuel, thermal spectrum, graphite moderation and floating deployment. Retained the developer's stated supply-chain rationale. |
| SSR-W | O’Sullivan, G4SR 2024, slides 5–6, including the slide-5 diagram | Confirmed fast chloride fuel in pins, separate coolant, and salt preparation description. No change needed. |
| Thorizon One | de Groot et al., FR26-696, §§5.1–5.4; ENDURANCE D1.1, pp. 40–43 | Corrected the replacement unit: the complete cartridge. Filled the previously unspecified salt family from ENDURANCE. No claim about individual-component replacement is retained. |
| MCFR | TerraPower's 2024 technology overview, both pages | Confirmed fast chloride design and MCRE purpose. Changed “continuous” to “online” reprocessing, matching the developer's stated scope. |
| ARAMIS-P | ENDURANCE D1.1, pp. 7–10; Pascal et al. publisher abstract; Mascaron et al. model description, §2 and Table 1 | Narrowed the fuel-cycle description to plutonium; identified the six loops as fuel loops. The full Pascal article was not available in this check; its abstract was not the sole evidence for the architecture. |
| Stellarium | ENDURANCE D1.1, pp. 31–34; Stellaria concept page | Specified natural **fuel** circulation and the integral vessel arrangement. Added the internal flow guide; avoided implying that the entire plant is pump-free or that the vessel has no internals. |

## Source locations

Existing bibliography entries retained: `IAEA2023MSR`, `SaltfossReactor`, `Seaborg2023FuelChoice`, `OSullivan2024SSRW`, `DeGroot2026Thorizon`, `TerraPower2024MCFR`, `Pascal2026ARAMIS`.

Added `Merle2025ENDURANCE`: [Review of the EU MSR designs, D1.1, version 2.1](https://www.endurance-msr-project.eu/wp-content/uploads/2025/05/ENDURANCE_101164896_D1.1_Review-of-the-EU-MSR-designs_v2.1.pdf), submitted 4 March 2025. The contributing authors include representatives of CEA, Seaborg, Stellaria and Thorizon. Page numbers above are the printed report pages. Local downloaded copy: `build/design-verification-20260925/ENDURANCE_D1.1_v2.1.pdf` (ignored build material).

Additional cross-checks, not added as bibliography entries:

- [Terrestrial Energy 2025 annual report](https://www.sec.gov/Archives/edgar/data/2019804/000110465926036846/tmb-20251231x10k.htm), “IMSR innovation”, printed p. 25.
- [Saltfoss power platform](https://www.saltfoss.com/platform).
- [Mascaron et al., Recent progress on the application of molten salt reactor multiphysics models to the ARAMIS-P concept](https://doi.org/10.1016/j.nucengdes.2025.114565), §2 and Table 1 in the accessible publisher text.
- [Stellaria concept description](https://www.stellaria.fr/en/offre/).

The short table and the prose now describe the same replacement units, circulation systems and fuel-cycle scope. The subsection's existing `[htbp]` float placement and final `\FloatBarrier` are preserved.

Validation: `make pdf` completed successfully. The final LaTeX log has no undefined citations or references; the new bibliography entry resolves. The table was visually checked on PDF page 20 (printed page 6). Existing duplicate bibliography keys and layout warnings elsewhere were left unchanged.
