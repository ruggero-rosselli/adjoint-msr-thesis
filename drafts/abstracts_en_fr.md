# Thesis abstracts in English and French

Four versions of increasing length, from an email summary to a full thesis abstract.
Level 1 preserves the previously agreed wording. These drafts are not included in
the thesis build.

| Level | Use | English | Français |
| --- | --- | ---: | ---: |
| 1 | Super compact | 25 words | 35 mots |
| 2 | Short email paragraph | 73 words | 92 mots |
| 3 | Extended research summary | 154 words | 194 mots |
| 4 | Full thesis abstract | 327 words | 359 mots |

## Level 1 — Super compact

### English

This thesis develops and numerically verifies adjoint methods to efficiently calculate reactivity sensitivities in molten-salt reactors, accounting for coupled neutronics, heat transfer and fuel flow.

### Français

Cette thèse développe et vérifie numériquement des méthodes adjointes pour calculer efficacement les sensibilités de la réactivité des réacteurs à sels fondus, en tenant compte des couplages entre neutronique, transferts thermiques et écoulement du combustible.

## Level 2 — Short email paragraph

### English

This thesis develops continuous adjoint methods to evaluate how nuclear data, material properties and operating conditions affect the reactivity of molten-salt reactors. The approach accounts for coupled neutronics, heat transfer and fuel circulation in stationary calculations at prescribed power. It is applied to a one-dimensional fuel loop and a two-dimensional model implemented in FreeFEM. Comparisons with finite differences support the method, which obtains sensitivities to many parameters from a single coupled adjoint solution.

### Français

Cette thèse développe des méthodes adjointes continues pour évaluer l’influence des données nucléaires, des propriétés des matériaux et des conditions de fonctionnement sur la réactivité des réacteurs à sels fondus. L’approche prend en compte les couplages entre neutronique, transferts thermiques et circulation du combustible dans des calculs stationnaires à puissance imposée. Elle est appliquée à une boucle de combustible unidimensionnelle et à un modèle bidimensionnel implémenté dans FreeFEM. Les comparaisons avec des différences finies confortent la méthode, qui fournit les sensibilités à de nombreux paramètres à partir d’une seule résolution adjointe couplée.

## Level 3 — Extended research summary

### English

In molten-salt reactors, fuel circulation couples neutron production, heat transfer and the transport of radioactive precursors. Evaluating how input parameters affect reactivity therefore requires accounting for the response of the coupled system. This thesis develops a continuous adjoint approach for stationary calculations at prescribed fission power. A Lagrangian formulation provides the adjoint equations and sensitivity expressions, with explicit treatment of the normalisation and compatibility conditions associated with the neutron eigenvalue problem.

The method is first applied to a one-dimensional circulating-fuel model including delayed-neutron and decay-heat precursors. It is then extended to a finite-element model in FreeFEM with spatially resolved flow and temperature feedback. The direct solver is verified against independent codes using a two-dimensional cavity benchmark, and adjoint sensitivities are compared with finite differences. In the two-dimensional application, one coupled adjoint solution provides 103 parameter sensitivities, demonstrating the computational advantage of the approach while identifying numerical limitations for weak sensitivities and singular boundary data.

### Français

Dans les réacteurs à sels fondus, la circulation du combustible couple la production de neutrons, les transferts thermiques et le transport des précurseurs radioactifs. Évaluer l’influence des paramètres d’entrée sur la réactivité nécessite donc de prendre en compte la réponse du système couplé. Cette thèse développe une approche adjointe continue pour des calculs stationnaires à puissance de fission imposée. Une formulation lagrangienne fournit les équations adjointes et les expressions des sensibilités, en traitant explicitement les conditions de normalisation et de compatibilité associées au problème neutronique aux valeurs propres.

La méthode est d’abord appliquée à un modèle unidimensionnel de combustible circulant, incluant les précurseurs de neutrons retardés et de chaleur résiduelle. Elle est ensuite étendue à un modèle par éléments finis dans FreeFEM, avec résolution spatiale de l’écoulement et rétroaction thermique. Le solveur direct est vérifié par comparaison avec des codes indépendants sur un cas de référence en cavité bidimensionnelle, et les sensibilités adjointes sont comparées à des différences finies. Dans cette application, une seule résolution adjointe couplée fournit 103 sensibilités paramétriques, illustrant le gain de calcul tout en mettant en évidence des limites numériques pour les faibles sensibilités et les données aux limites singulières.

## Level 4 — Full thesis abstract

### English

In liquid-fuel molten-salt reactors, neutron production, heat transfer and fuel motion are closely coupled. Circulation redistributes delayed-neutron precursors and the species responsible for decay heat, while temperature changes feed back on the neutron balance. Sensitivity analysis must account for these interactions to determine how nuclear data, material properties and operating conditions affect reactor responses. Evaluating each sensitivity through a separate perturbed calculation becomes costly when many parameters are involved. This thesis develops continuous adjoint methods for efficient reactivity sensitivity analysis of stationary coupled reactor models at prescribed fission power.

A Lagrangian framework is used to derive the adjoint equations, their boundary conditions and the associated sensitivity expressions. Particular attention is given to the power constraint and the compatibility and normalisation conditions arising from the neutron eigenvalue problem. The approach is first implemented for a one-dimensional periodic fuel loop combining multigroup neutron diffusion, prescribed circulation, temperature feedback, and the transport of delayed-neutron and decay-heat precursors. This model provides a controlled setting for deriving and numerically checking the coupled sensitivities.

The method is then extended to a finite-element implementation in FreeFEM, coupling neutron diffusion and delayed-neutron precursor transport with incompressible flow and heat transfer. The direct solver is verified against independent codes using the two-dimensional CNRS cavity benchmark. A partitioned adjoint algorithm solves the coupled sensitivity problem; separating the neutron-flux and precursor equations avoids solving the singular combined neutronics system directly.

Comparisons with finite differences support the implemented sensitivities across a broad set of parameters. In the two-dimensional application, relative discrepancies for the neutron diffusion coefficients and cross-sections remain below 0.06%. Larger relative discrepancies generally concern weak sensitivities; the imposed lid velocity is a specific exception, plausibly associated with corner singularities. Once the reference state is available, one coupled adjoint solution provides 103 parameter sensitivities through inexpensive post-processing, compared with 103 additional coupled calculations for forward finite differences. These results establish a practical framework for sensitivity analysis that retains the interactions between neutron physics, heat transfer and fuel circulation.

### Français

Dans les réacteurs à sels fondus à combustible liquide, neutronique, transferts thermiques et écoulement sont étroitement couplés. La circulation redistribue les précurseurs de neutrons retardés et les espèces responsables de la chaleur résiduelle, tandis que la température modifie le bilan neutronique. L’analyse de sensibilité doit intégrer ces interactions pour déterminer l’influence des données nucléaires, des propriétés des matériaux et des conditions de fonctionnement. Répéter un calcul perturbé pour chaque paramètre devient coûteux lorsque leur nombre augmente. Cette thèse développe des méthodes adjointes continues pour calculer efficacement les sensibilités de la réactivité de modèles couplés stationnaires à puissance de fission imposée.

Un cadre lagrangien permet de dériver les équations adjointes, leurs conditions aux limites et les expressions des sensibilités. Une attention particulière est portée à la contrainte de puissance et aux conditions de compatibilité et de normalisation du problème neutronique aux valeurs propres. L’approche est d’abord implémentée sur une boucle périodique unidimensionnelle associant diffusion neutronique multigroupe, circulation imposée, rétroaction thermique et transport des précurseurs de neutrons retardés et de chaleur résiduelle. Ce modèle permet de dériver et de vérifier numériquement les sensibilités couplées.

La méthode est ensuite étendue à une formulation par éléments finis dans FreeFEM, couplant diffusion neutronique, transport des précurseurs de neutrons retardés, écoulement incompressible et transferts thermiques. Le solveur direct est vérifié par comparaison avec des codes indépendants sur le cas de référence CNRS en cavité bidimensionnelle. Un algorithme adjoint partitionné résout le problème couplé ; séparer les équations du flux neutronique et des précurseurs évite de résoudre directement le système neutronique combiné singulier.

Les comparaisons avec des différences finies confortent les sensibilités calculées. Dans l’application bidimensionnelle, les écarts relatifs pour les coefficients de diffusion neutronique et les sections efficaces restent inférieurs à 0,06 %. Les écarts plus élevés concernent généralement les faibles sensibilités ; la vitesse du couvercle constitue une exception, vraisemblablement liée aux singularités dans les coins. Une fois l’état de référence obtenu, une seule résolution adjointe couplée fournit 103 sensibilités paramétriques par post-traitement peu coûteux, contre 103 calculs couplés supplémentaires pour les différences finies. Ces résultats établissent un cadre pratique d’analyse de sensibilité conservant les interactions entre neutronique, transferts thermiques et circulation du combustible.
