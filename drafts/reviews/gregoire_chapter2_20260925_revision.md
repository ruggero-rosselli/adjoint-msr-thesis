# Chapter 2: Grégoire’s partial review

- Independent branch: `review/gregoire-chapter2-20260925`.
- Branch point: `10ecbd1`, the common pre-review revision; its active manuscript is identical to the sent source `ebf3d7b`.
- Reviewed snapshot: `2026-09-22_141919_full_ebf3d7b-source-clean`.
- Renamed feedback: `versions/feedback/2026-09-25_001123_full_feedback-ga.pdf`.
- [The 17 PDF annotations](gregoire_chapter2_20260925_annotations.md).

This is a partial review of the original Sections 2.1–2.2. In the accompanying message, Grégoire requests explicit discussion of chemical corrosion, with two or three papers or reviews covering the problem and proposed mitigation. His recollection that corrosion might be the principal obstacle is treated as a question to investigate, not as a claim to adopt without evidence.

## Annotation dispositions

| Comments | Revision |
| --- | --- |
| 1 and accompanying message | Identify corrosion as a major materials challenge, explain the problem and main mitigation approaches briefly, and add specific literature. |
| 2 | Spell out “chapters” in the flagged book citation. |
| 3–4 | Define neutron speed as a magnitude and make the scalar/angular flux dependencies on position, time and direction explicit. |
| 5–8 | State the need for initial and boundary data and use the explicit normal derivative notation. |
| 9 | Remove the vague conservative-form sentence and state the precursor transport data explicitly. |
| 10–11 | Name mass and momentum in the fluid subsection title and explain prescribed-pressure traction with its qualification. |
| 12 | Rephrase the sentence about decay-heat groupings. The original “need not” was a grammatical modal use, not a missing singular verb ending. |
| 13–15 | Supply initial/boundary-data reminders; make zero inventory loss a boundary condition; distinguish thermal insulation from no fluid penetration. |
| 16 | Replace the temperature-difference shorthand that could be read as the Laplacian. |
| 17 | Identify the fundamental neutron–precursor eigenproblem when introducing the multiplication factor, before discussing criticality indicators. |

## Scientific wording

- Corrosion is described as a major challenge, without ranking it universally above all other difficulties or claiming that proposed mitigation solves it for an operating reactor.
- A prescribed traction is broader than an imposed pressure. A pure normal pressure load is identified as a particular traction condition.
- No-slip eliminates heat advection through a stationary wall; it does not by itself imply thermal insulation, which also requires zero conductive normal heat flux.
- “First eigenvalue” depends on whether the eigenvalue is defined as the multiplication factor or its reciprocal. The text identifies the fundamental nonnegative neutron mode explicitly.

## Integration

Grégoire’s independent branch preserves the sent chapter order. The combined branch `review/chapter2-cp-ga-20260925` retains Cyril’s restructuring and carries these local corrections to their corresponding locations, including the buoyancy paragraph moved into the fluid subsection. Both independent review branches remain available.

## Corrosion references

The paragraph cites Guo et al. (2018), a broad fluoride/chloride corrosion review, and Delpech et al. (2024), a recent mitigation study. Both paper bodies were read; two sources meet the requested range without adding a redundant third reference. [Metadata and supporting pages](gregoire_corrosion_sources.md).


The merge preserves Cyril’s fast-cavity scope, headings, model choices and source qualifications. Grégoire’s corrosion paragraph replaces the short generic materials discussion within the “Remaining challenges” paragraph; the following operational challenges remain. Both sets of added bibliography entries and both feedback archive entries are retained.
