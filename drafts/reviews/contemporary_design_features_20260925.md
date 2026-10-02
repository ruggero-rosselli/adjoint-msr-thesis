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

## Expanded-table trial

Checkpoint before this experiment: `b7d554b` (the original five-column table is intact there). The trial divides the comparison into physical characteristics and power/uses/features, retaining the seven concepts in the same order. Both tables remain portrait floats at the existing `\small` size, without scaling.

Additional fields were checked as follows:

- IMSR: IAEA TRS 489, pp. 255–256: low-enriched uranium, fuel as coolant, approximately 440 MW thermal / 195 MW electric per core unit. These are the rounded values in the cited 2023 account, not the output of the two-reactor plant. The developer's 2025 annual report lists 2 × 442 MW thermal and 2 × 195 MW electric for the plant.
- seaMSR-100: current Saltfoss reactor page: low-enriched uranium, 250 MW thermal / 100 MW electric per reactor, electricity and industrial heat.
- SSR-W: O’Sullivan 2024, slides 3, 5–6: recycled transuranics, 300–500 MW electric per reactor, fuel-assembly replacement. IAEA TRS 489, p. 279, identifies the separate primary coolant as a fluoride salt. Do not turn the 1,200 MW thermal burnup-model assumption on slide 9 into an extra rated-power claim, or substitute the older SSR-W300 peak-storage rating.
- Thorizon: de Groot et al. 2026, §§5.1 and 6.1: 250 MW thermal / approximately 100 MW electric, steam supply, recycled actinides and depleted uranium in the current fuel-cycle proposal. The 2025 ENDURANCE report supplies the chloride classification; its broader U/Pu/Th fuel discussion is not treated as the sole current fuel choice.
- MCFR: the cited TerraPower overview does not fix a commercial power rating or fuel actinide choice. Both fields are marked unspecified; the uranium fuel of MCRE is not silently assigned to the commercial MCFR.
- ARAMIS-P: ENDURANCE D1.1, pp. 6–10, and Pascal et al.: plutonium fuel, 300 MW thermal, plutonium conversion and electricity production.
- Stellarium: ENDURANCE D1.1, pp. 31–34: fuel composition and the 250 MW thermal design; the larger 500 MW thermal variant is mentioned in the table note. No electrical rating is inferred from efficiency or taken from the inconsistent older website wording.

The core-coolant column concerns heat removal from the fuel region; it does not describe every intermediate or secondary circuit. U, Pu and Th are explained in the table note. The shared fuel state (liquid) is given in the first caption, rather than repeated in seven cells.

Trial validation: the isolated two-page preview has no overfull boxes. `make pdf` completed successfully (181 pages), with no undefined citations or references. Both tables were visually checked in the full manuscript: PDF pages 20–21, printed pages 6–7. They appear consecutively, retain readable text, and remain within the page margins.

## Consolidated table

Following the user's review of the two-table trial (`99d8478`), the comparison now has one table with four columns. The common spectrum/moderator/salt combinations appear once as group headings. The coolant and intended-use columns are removed; the SSR-W coolant exception and specialised actinide-consumption objectives remain in the features column. The original `\small` font, `\arraystretch` and portrait page orientation are retained.

The MCFR entry no longer treats absence of online reprocessing as a distinguishing feature. Its associated MCRE experiment is retained as a programme detail, supported by `TerraPower2024MCFR`, p. 2. This is not a claim of unique reactor architecture. Further checking included TerraPower's [current programme page](https://www.terrapower.com/future/) and the developer report [Representative Neutronics Models of MCFR Reactors](https://www.researchgate.net/publication/372522251_Representative_Neutronics_Models_of_MCFR_Reactors), MCFR-ENG-PRSNT-0021 Rev. 0, 6 February 2023, especially §3.1. These describe experimental, demonstration and commercial versions; their specific fuel and power specifications have not been silently substituted for the generic MCFR row. A uranium–plutonium breeding cycle also does not by itself distinguish MCFR from every other concept listed.

The removed second table label has no remaining manuscript references. The one-table label remains `tab:background-msr-designs`.

Consolidated-table validation: `make pdf` completed successfully with no undefined citations or references. The final table, including SSR-W assembly replacement, was visually checked on PDF page 20 (printed page 6); it fits on one portrait page at the unchanged font size. The original single-table checkpoint (`b7d554b`) and the two-table trial (`99d8478`) remain in history.

## Copenhagen Atomics substitution and selection scope

At the user's request, Copenhagen Atomics replaces MCFR in the table and accompanying prose. The table now includes a third group heading for the heavy-water-moderated thermal design. Font size, column widths and portrait orientation are unchanged.

Added `CopenhagenAtomicsTechnology`, the developer's [Onion Core Reactor Technology](https://copenhagenatomics.com/technology/) page, accessed 25 September 2026. It supports the 100 MW thermal rating, heavy-water moderator, fluoride salts, containerised module and separate thorium blanket. The row follows the first proposed commercial version's low-enriched uranium fuel; recycled-transuranic starting fuel is described only as a later option. ENDURANCE D1.1, pp. 16–17, independently records the moderator and power under the older “Waste Burner” name, but does not distinguish the newer fuel-cycle stages as clearly.

The selection is explicitly illustrative, with emphasis on French fast-spectrum cavity concepts relevant to the thesis. It is not a maturity or commercial-prospect ranking. Copenhagen Atomics adds an architectural contrast that the removed generic MCFR row did not provide. The caption now says “Examples”.

MCFR was **not** removed on the factual premise that the programme had been abandoned. [INL reported on 3 December 2025](https://inl.gov/feature-story/idaho-lab-produces-first-ever-fuel-for-fast-molten-salt-reactor-experiment-opening-door-to-maritime-commercial-reactor-deployment/) that it had begun enriched fuel-salt production for MCRE and explicitly linked the experiment to MCFR development. This is evidence of continued development at that date, not a guarantee about commercial deployment. No abandonment claim is added to the thesis.

A maturity cross-check also consulted [PSI's BALDER FAQ](https://www.psi.ch/en/ahl/faqs-on-the-balder-project): its Q2/2026 update anticipates first tests no earlier than 2028, subject to licensing. Neither that statement nor vendor performance ambitions supports calling the seven entries the “most advanced” or “most promising” concepts. The manuscript therefore uses the illustrative scope authorised by the user.

Substitution validation: `make pdf` completed successfully with no undefined citations or references. The revised table was visually checked on PDF page 20 (printed page 6): it remains on one portrait page with unchanged font size and column widths, and the final LaTeX log reports no overflow in `designs.tex`. No MCFR, MCRE or TerraPower mention remains in Chapter 2.

## ARAMIS variants and programme attribution (28 September 2026)

Expanded the single ARAMIS table row and its paragraph to cover ARAMIS-P and ARAMIS-A. ENDURANCE D1.1, sections 2.1–2.2 and Table 2 (printed pp. 7–9), explicitly distinguishes their objectives and fuels: plutonium conversion for P, and americium transmutation using plutonium–americium fuel for A. It identifies the original CEA–Orano work and the subsequent CEA-led ISAC collaboration with CNRS, EDF, Framatome and Orano. The 2020 starting date comes from Pascal et al.; ENDURANCE gives 2022 for ISAC. This describes origins and scope, without asserting an exclusive present-day boundary between the programmes. The common 300 MW thermal rating and six-loop architecture are supported for both variants by Table 2. The table now says “CEA and partners”, with the precise affiliations explained in the paragraph, and removes the repeated plutonium-consumption feature.

These are the two publicly named ARAMIS variants identified in the checked sources; no exhaustive claim about every internal design iteration is made. The publicly described ATHENA is a separate name for a larger ISAC-related comparison concept, not added as a third ARAMIS variant. Cross-checks: Mascaron et al., doi:10.1016/j.nucengdes.2025.114565 (introduction, original ARAMIS-P collaboration versus ISAC); CEA's 2024 IRESNE internship catalogue (ARAMIS-A within ISAC); FR26 contribution 38711 (ARAMIS-A and ATHENA fuel-cycle comparison). No new bibliography entry was needed.

ARAMIS update validation: `make pdf` completed successfully, with no undefined citations or references and no overflow in the edited subsection. The table was visually checked on PDF page 20 (printed page 6); it still fits one portrait page at the unchanged font size. Existing user edits, including the shortened table note and Moltex citations, were preserved.
