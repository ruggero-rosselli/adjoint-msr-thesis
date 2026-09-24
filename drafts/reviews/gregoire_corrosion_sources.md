# Grégoire corrosion-source check (2026-09-25)

## Recommendation
Use **two** sources in the short thesis paragraph: Guo2018Corrosion (broad review) and Delpech2024Corrosion (recent CNRS/CEA experimental mitigation paper). This meets the requested 2--3 papers and avoids a bibliography pile-up. Zhang2018Redox is a verified optional third review, but is not needed for any claim in the draft below.

Both loaded bibliographies (`references.bib`, `msr1D.bib`) were searched by title, DOI and author and have no duplicate of these works. A narrow filename search of `storage/` and `papers/` found no corrosion-specific copies. Ready-to-add entries, verified against Crossref and publisher/author-institution records, are in `build/gregoire-review/sources/corrosion-proposed-entries.bib`. The manuscript uses Guo2018Corrosion and Delpech2024Corrosion; Zhang2018Redox was not added.

Downloaded PDFs, extracted text and metadata are retained under `build/gregoire-review/sources/` in the main checkout.

## 1. Broad review, actual scanned paper inspected
Shaoqiang Guo, Jinsuo Zhang, Wei Wu and Wentao Zhou, “Corrosion in the molten fluoride and chloride salts and materials development for nuclear applications”, Progress in Materials Science 97 (2018) 448--487. DOI: https://doi.org/10.1016/j.pmatsci.2018.05.003
Publisher: https://www.sciencedirect.com/science/article/pii/S0079642518300537
Full paper: `Guo2018Corrosion.pdf` (40-page scan; downloaded original publisher paper from xylenepower mirror, bibliographic facts independently checked with publisher/Crossref). `Guo2018-p*-small.jpg` are rendered evidence pages.
- Printed p449 = PDF p2: water/oxygen contamination may make the salt more oxidising, leading to attack of Ni/Fe/Cr constituents of structural materials; corrosion products also affect salt properties. Introduces alloy compatibility and redox control. It also says pure-salt corrosion can be low: avoid implying all molten salts are intrinsically equally aggressive.
- Printed pp479--480 = PDF pp32--33, section5.3: alloy composition changes corrosion behaviour. Do not infer one universally superior alloy or universal protective oxide/coating strategy.
- Printed p481 = PDF p34, section6: redox buffering, gas-phase/metal/dissolved-salt control, and salt purification. Mechanism: make environment less oxidising; performance involves both thermodynamics and kinetics.
- Printed p455 = PDF p8, section3.2.3: oxidising structural-metal contaminants also matter. No need to detail those species in the manuscript.

## 2. Recent mitigation experiments, actual full text inspected
Sylvie Delpech, Charly Carrière, Alexandre Chmakoff, Laure Martinelli, Davide Rodrigues and Céline Cannes, “Corrosion Mitigation in Molten Salt Environments”, Materials 17(3) (2024), article581. DOI: https://doi.org/10.3390/ma17030581
Publisher: https://www.mdpi.com/1996-1944/17/3/581
Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC10856529/
Local PDF: `Delpech2024Corrosion.pdf`; extracted body: `Delpech2024Corrosion.txt`.
- pp1--2: MSR-focused motivation and dependence on salt environment/purity; proposed control methods announced.
- pp8--10, section5.1: control of uranium oxidation-state ratio in fluoride systems; potential evolves during operation; reducing-metal addition discussed. These details support a plain phrase about monitoring/controlling the chemical state, not a detailed chemistry digression.
- pp10--11, section5.2 and Figures9--10: 360h immersion comparison at530degC for AISI304L/HastelloyC276 in LiCl--LiF with/without imposed potential. Severe corrosion without potential control; no corrosion observed with it in this experiment. This is laboratory evidence, not industrial lifetime qualification.
- pp14--16, section5.3/Figure14: one-week304L tests at500degC in LiCl--KCl with/without titanium addition.
- p16 conclusions: longer-term experiments and optimisation remain planned. Supports the final qualification about establishing durable performance for the reactor conditions, without asserting the issue is unsolved in every possible configuration.

## 3. Optional third review, metadata and full body checked online
Jinsuo Zhang et al., “Redox potential control in molten salt systems for corrosion mitigation”, Corrosion Science144 (2018)44--53. DOI: https://doi.org/10.1016/j.corsci.2018.08.035
Publisher body/excerpts: https://www.sciencedirect.com/science/article/pii/S0010938X18307078
Author institution metadata: https://impact.ornl.gov/en/publications/redox-potential-control-in-molten-salt-systems-for-corrosion-miti/
Official deposited PDF located: https://www.osti.gov/pages/servlets/purl/1474461 (download fails here with TLS/timeout, no local PDF).
The original article's full text, including page numbers, was read through a public Scribd reproduction: https://www.scribd.com/document/721040600/1-s2-0-S0010938X18307078-main
- p47 section3.2: reducing dissolved impurities and controlling salt chemistry with gas mixtures.
- pp48--49 sections3.3--3.4: reducing-metal and dissolved-salt control.
- p52 conclusion: measurement essential to avoid excessive reduction; then-current long-duration/loop/reactor chemistry limits. Do not present its 2018 statements about absent tests as current2026 facts.

## Suggested restrained paragraph (~110 words, two citations)
Chemical corrosion remains a major materials challenge. At operating temperature, fuel and coolant salts can dissolve constituents of the alloys used in vessels, pipes and heat exchangers; the extent of attack depends on both the alloy and the salt chemistry, including impurities such as moisture~\cite{Guo2018Corrosion}. Mitigation therefore combines the choice of compatible materials with salt purification and control of the salt's redox state, that is, its oxidising or reducing character. Recent experiments show how controlling this state can limit corrosion, but the effectiveness and durability of these measures must be established under the conditions of each proposed reactor~\cite{Delpech2024Corrosion}.

No claim that corrosion is universally THE principal obstacle; no claim that mitigation has already solved full-reactor lifetime qualification. Coatings omitted to keep the prose modest and readily explainable.
