# Thesis abstracts in English and French

Four versions of increasing length, from an email summary to a full thesis abstract.
These drafts are not included in the thesis build.

| Level | Use | English | Français |
| --- | --- | ---: | ---: |
| 1 | Super compact | 33 words | 42 mots |
| 2 | Short email paragraph | 79 words | 105 mots |
| 3 | Extended research summary | 181 words | 224 mots |
| 4 | Full thesis abstract | 344 words | 492 mots |

## Level 1 Super compact

### English

This thesis develops and verifies coupled adjoint methods for efficient sensitivity analysis of molten-salt reactors, using variational formulations and a Lagrangian framework to account for interactions between neutronics, heat transfer and fuel flow.

### Français

Cette thèse développe et vérifie des méthodes adjointes couplées pour analyser efficacement les sensibilités des réacteurs à sels fondus, en utilisant des formulations variationnelles et un cadre lagrangien pour prendre en compte les interactions entre neutronique, transferts thermiques et écoulement du combustible.

## Level 2 Short email paragraph

### English

Sensitivity analysis for reactor optimisation and uncertainty assessment often involves many input parameters and few responses, making adjoint methods particularly efficient. In molten-salt reactors, even stationary calculations couple neutronics, precursor transport, heat transfer and fuel flow. This thesis develops continuous adjoints for these coupled models using variational formulations and a Lagrangian framework. The approach is first developed in a simplified one-dimensional finite-volume model, then applied to a two-dimensional finite-element model in FreeFEM. Reactivity sensitivities are verified against finite differences.

### Français

L’analyse de sensibilité pour l’optimisation des réacteurs et l’évaluation des incertitudes implique souvent de nombreux paramètres d’entrée et peu de réponses, ce qui rend les méthodes adjointes particulièrement efficaces. Dans les réacteurs à sels fondus, même les calculs stationnaires couplent neutronique, transport des précurseurs, transferts thermiques et écoulement du combustible. Cette thèse développe les adjoints continus de ces modèles couplés à partir de formulations variationnelles et d’un cadre lagrangien. L’approche est d’abord développée sur un modèle unidimensionnel simplifié en volumes finis, puis appliquée à un modèle bidimensionnel en éléments finis dans FreeFEM. Les sensibilités de la réactivité sont vérifiées par comparaison avec des différences finies.

## Level 3 Extended research summary

### English

Reactor optimisation and uncertainty assessment often involve sensitivities to many input parameters. Adjoint methods are particularly efficient when the number of responses is small. For liquid-fuel molten-salt reactors, however, even stationary calculations couple neutronics, precursor transport, heat transfer and flow, so these interactions must be included in the adjoint problem. This thesis uses variational formulations and a Lagrangian framework to derive continuous coupled adjoints for reactor core calculations.

A simplified one-dimensional fuel loop, implemented in Python using finite volumes, provides a controlled setting for developing and checking the approach. The method is then extended to a multidimensional formulation coupling multigroup neutron diffusion and delayed-neutron precursor transport with the Navier–Stokes and heat equations. FreeFEM allows the weak formulations and sensitivity integrals to be expressed directly in a finite-element implementation. The direct solver is verified against independent codes on the two-dimensional CNRS cavity benchmark. Comparisons with finite differences assess the adjoint sensitivities; one coupled adjoint solution supplies derivatives with respect to 103 scalar parameters. Extensions to responses such as power peaking and maximum temperature would broaden its use in optimisation and uncertainty-propagation studies.

### Français

L’optimisation des réacteurs et l’évaluation des incertitudes font souvent intervenir des sensibilités à de nombreux paramètres d’entrée. Les méthodes adjointes sont particulièrement efficaces lorsque le nombre de réponses est faible. Pour les réacteurs à sels fondus à combustible liquide, même les calculs stationnaires couplent toutefois neutronique, transport des précurseurs, transferts thermiques et écoulement ; ces interactions doivent donc être incluses dans le problème adjoint. Cette thèse utilise des formulations variationnelles et un cadre lagrangien pour dériver des adjoints continus couplés applicables aux calculs de cœur.

Une boucle de combustible unidimensionnelle simplifiée, implémentée en Python par volumes finis, fournit un cadre maîtrisé pour développer et vérifier l’approche. Celle-ci est ensuite étendue à une formulation multidimensionnelle couplant diffusion neutronique multigroupe et transport des précurseurs de neutrons retardés aux équations de Navier–Stokes et de la chaleur. FreeFEM permet d’exprimer directement les formulations faibles et les intégrales de sensibilité dans une implémentation par éléments finis. Le solveur direct est vérifié par comparaison avec des codes indépendants sur le cas de référence CNRS en cavité bidimensionnelle. Les sensibilités adjointes sont comparées à des différences finies ; une seule résolution adjointe couplée fournit les dérivées par rapport à 103 paramètres scalaires. Des extensions à des réponses telles que le facteur de forme de la puissance et la température maximale élargiraient les possibilités d’application en optimisation et en propagation des incertitudes.

## Level 4 Full thesis abstract

### English

Sensitivity analysis supports reactor optimisation and uncertainty assessment, but evaluating derivatives through repeated perturbed calculations becomes costly when many inputs are involved. Adjoint methods are particularly suited to problems with many parameters and few responses. In liquid-fuel molten-salt reactors, even stationary calculations couple neutronics, heat transfer and flow. Although adjoint methods are well established in reactor physics, these interactions require a coupled treatment of the sensitivity problem.

This thesis develops continuous adjoints for stationary reactor models. Variational formulations and the Lagrangian framework of constrained optimisation provide a systematic way to derive the coupled adjoint equations and sensitivity expressions while accounting for the power constraint and the neutron eigenvalue problem.

A simplified one-dimensional fuel loop first provides a controlled setting combining multigroup neutron diffusion, prescribed circulation, decay-heat precursor transport, and temperature feedback. Direct and adjoint problems are implemented in Python using finite volumes. A partitioned adjoint iteration handles the singular neutronics problem through eigenvalue shifting. Reactivity sensitivities to selected scalar parameters are compared with finite differences.

The approach is then extended to a multidimensional formulation coupling multigroup neutron diffusion with the Navier–Stokes and heat equations, including temperature feedback. A finite-element implementation in FreeFEM uses SUPG stabilisation for the advective transport of delayed-neutron precursors and heat. FreeFEM’s weak-form interface allows the code for the adjoint equations and sensitivity integrals to follow their analytical expressions closely. The direct solver is verified against independent codes on the CNRS benchmark, which models a two-dimensional lid-driven cavity filled with fuel salt.

In the two-dimensional application, once the reference state is available, one coupled adjoint solution provides reactivity sensitivities to nuclear data, material properties and operating parameters through post-processing. Comparisons with finite differences support the implementation, with larger relative discrepancies for some weak sensitivities and the sensitivity to lid velocity. At the studied operating point, equal relative changes in power, the thermal expansion coefficient and the heat-removal coefficient affect reactivity much more strongly than changes in lid velocity or viscosity. Extending the analysis to responses such as power peaking and maximum temperature would broaden its use in optimisation and uncertainty-propagation studies.

### Français

L’analyse de sensibilité intervient dans l’optimisation des réacteurs et l’évaluation des incertitudes. Le calcul des dérivées par perturbation des paramètres peut toutefois devenir coûteux lorsque ceux-ci sont nombreux. Les méthodes adjointes sont alors particulièrement avantageuses si le nombre de grandeurs d’intérêt reste faible. Dans les réacteurs à sels fondus à combustible liquide, la neutronique, les transferts thermiques et l’écoulement sont couplés, y compris en régime stationnaire. L’application des méthodes adjointes, bien établies en physique des réacteurs, exige donc de prendre en compte l’ensemble de ces couplages.

Cette thèse porte sur le développement de méthodes adjointes continues pour des modèles stationnaires de réacteurs. Les formulations variationnelles et le formalisme lagrangien de l’optimisation sous contraintes permettent d’établir systématiquement les équations adjointes couplées et les expressions des sensibilités, en tenant compte de la contrainte de puissance et du problème neutronique aux valeurs propres.

Un modèle unidimensionnel simplifié de boucle de combustible sert d’abord de cadre au développement de la méthode. Il associe la diffusion neutronique multigroupe, une circulation imposée, le transport des précurseurs de chaleur résiduelle, ainsi que la rétroaction thermique. Les problèmes direct et adjoint sont discrétisés par la méthode des volumes finis et résolus en Python. La résolution de l’adjoint repose sur un algorithme itératif partitionné, avec un décalage spectral pour traiter la singularité du problème neutronique. Les sensibilités de la réactivité à quelques paramètres scalaires sont comparées à celles obtenues par différences finies.

L’approche est ensuite étendue à une formulation multidimensionnelle couplant la diffusion neutronique multigroupe aux équations de Navier–Stokes et de la chaleur, avec prise en compte de la rétroaction thermique. La mise en œuvre dans FreeFEM repose sur la méthode des éléments finis, avec une stabilisation SUPG pour le transport par advection des précurseurs de neutrons retardés et de la chaleur. La syntaxe de FreeFEM permet de transcrire dans le code les formulations faibles des problèmes adjoints et les intégrales de sensibilité en restant proche de leur écriture mathématique. Le solveur direct est vérifié par comparaison avec des codes indépendants sur le cas de référence du CNRS : une cavité bidimensionnelle remplie de sel combustible, dont l’écoulement est entraîné par un couvercle mobile.

Dans le cas bidimensionnel étudié, une fois l’état de référence calculé, une seule résolution du problème adjoint couplé permet d’obtenir par post-traitement les sensibilités de la réactivité aux données nucléaires, aux propriétés des matériaux et aux paramètres de fonctionnement. Les sensibilités obtenues concordent globalement avec celles calculées par différences finies, malgré des écarts relatifs plus élevés pour certaines faibles sensibilités et pour la sensibilité à la vitesse du couvercle. Au point de fonctionnement étudié, à variations relatives égales, la réactivité est nettement plus sensible à la puissance, au coefficient de dilatation thermique et au coefficient d’échange thermique volumique qu’à la vitesse du couvercle ou à la viscosité. L’étude d’autres grandeurs d’intérêt, telles que le facteur de forme de la puissance et la température maximale, ouvrirait de nouvelles possibilités d’application à l’optimisation et à la propagation des incertitudes.
