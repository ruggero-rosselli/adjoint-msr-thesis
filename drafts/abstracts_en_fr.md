# Thesis abstracts in English and French

Four versions of increasing length, from an email summary to a full thesis abstract.
These drafts are not included in the thesis build.

| Level | Use | English | Français |
| --- | --- | ---: | ---: |
| 1 | Super compact | 33 words | 42 mots |
| 2 | Short email paragraph | 79 words | 105 mots |
| 3 | Extended research summary | 185 words | 231 mots |
| 4 | Full thesis abstract | 344 words | 424 mots |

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

Reactor optimisation and uncertainty assessment often involve sensitivities to many input parameters. Adjoint methods are particularly efficient when the number of responses is small. For liquid-fuel molten-salt reactors, however, even stationary calculations couple neutronics, precursor transport, heat transfer and flow, so these interactions must be included in the adjoint problem. This thesis uses variational formulations and a Lagrangian framework to derive continuous coupled adjoints for reactivity sensitivity analysis at prescribed fission power.

A simplified one-dimensional fuel loop, implemented in Python using finite volumes, provides a controlled setting for developing and checking the approach. The method is then extended to a multidimensional formulation coupling multigroup neutron diffusion and delayed-neutron precursor transport with the Navier–Stokes and heat equations. FreeFEM allows the weak formulations and sensitivity integrals to be expressed directly in a finite-element implementation. The direct solver is verified against independent codes on the two-dimensional CNRS cavity benchmark. Comparisons with finite differences assess the adjoint sensitivities; one coupled adjoint solution supplies derivatives with respect to 103 scalar parameters. Extensions to responses such as power peaking and maximum temperature would broaden its use in optimisation and uncertainty-propagation studies.

### Français

L’optimisation des réacteurs et l’évaluation des incertitudes font souvent intervenir des sensibilités à de nombreux paramètres d’entrée. Les méthodes adjointes sont particulièrement efficaces lorsque le nombre de réponses est faible. Pour les réacteurs à sels fondus à combustible liquide, même les calculs stationnaires couplent toutefois neutronique, transport des précurseurs, transferts thermiques et écoulement ; ces interactions doivent donc être incluses dans le problème adjoint. Cette thèse utilise des formulations variationnelles et un cadre lagrangien pour dériver des adjoints continus couplés et calculer les sensibilités de la réactivité à puissance de fission imposée.

Une boucle de combustible unidimensionnelle simplifiée, implémentée en Python par volumes finis, fournit un cadre maîtrisé pour développer et vérifier l’approche. Celle-ci est ensuite étendue à une formulation multidimensionnelle couplant diffusion neutronique multigroupe et transport des précurseurs de neutrons retardés aux équations de Navier–Stokes et de la chaleur. FreeFEM permet d’exprimer directement les formulations faibles et les intégrales de sensibilité dans une implémentation par éléments finis. Le solveur direct est vérifié par comparaison avec des codes indépendants sur le cas de référence CNRS en cavité bidimensionnelle. Les sensibilités adjointes sont comparées à des différences finies ; une seule résolution adjointe couplée fournit les dérivées par rapport à 103 paramètres scalaires. Des extensions à des réponses telles que le facteur de forme de la puissance et la température maximale élargiraient les possibilités d’application en optimisation et en propagation des incertitudes.

## Level 4 Full thesis abstract

### English

Sensitivity analysis supports reactor optimisation and uncertainty assessment, but evaluating derivatives through repeated perturbed calculations becomes costly when many inputs are involved. Adjoint methods are particularly suited to problems with many parameters and few responses. In liquid-fuel molten-salt reactors, even stationary calculations couple neutronics, delayed-neutron precursor transport, heat transfer and flow. Although adjoint methods are well established in reactor physics, these interactions require a coupled treatment of the sensitivity problem.

This thesis develops continuous adjoints for stationary reactor models at prescribed fission power. Variational formulations and the Lagrangian framework of constrained optimisation provide a systematic way to derive the coupled adjoint equations and sensitivity expressions while accounting for the power constraint and the neutron eigenvalue problem.

A simplified one-dimensional fuel loop first provides a controlled setting combining multigroup neutron diffusion, prescribed circulation, delayed-neutron and decay-heat precursor transport, and temperature feedback. Direct and adjoint problems are implemented in Python using finite volumes. A partitioned adjoint iteration handles the singular neutronics problem through eigenvalue shifting. Reactivity sensitivities to selected scalar parameters are compared with finite differences.

The approach is then extended to a multidimensional formulation coupling multigroup neutron diffusion and delayed-neutron precursor transport with the Navier–Stokes and heat equations, including temperature feedback. A finite-element implementation in FreeFEM uses SUPG stabilisation for advective transport and is tested on a two-dimensional cavity. FreeFEM’s weak-form interface allows the code for the adjoint equations and sensitivity integrals to follow their analytical expressions closely. The direct solver is verified against independent codes on the CNRS benchmark.

In the two-dimensional application, once the reference state is available, one coupled adjoint solution provides 103 reactivity sensitivities to nuclear data, material properties and operating parameters, compared with 103 perturbed coupled solves for forward finite differences. Relative discrepancies for neutron diffusion coefficients and cross-sections remain below 0.06%. Some weak sensitivities and the imposed lid velocity exhibit larger relative discrepancies. These comparisons provide numerical verification of the coupled sensitivity implementation and identify its remaining limitations. Extending the analysis to responses such as power peaking and maximum temperature would broaden its use in optimisation and uncertainty-propagation studies.

### Français

L’analyse de sensibilité contribue à l’optimisation des réacteurs et à l’évaluation des incertitudes, mais le calcul des dérivées par perturbations successives devient coûteux lorsque les paramètres sont nombreux. Les méthodes adjointes conviennent particulièrement aux problèmes comportant de nombreux paramètres et peu de réponses. Dans les réacteurs à sels fondus à combustible liquide, même les calculs stationnaires couplent neutronique, transport des précurseurs de neutrons retardés, transferts thermiques et écoulement. Bien que les méthodes adjointes soient établies en physique des réacteurs, ces interactions nécessitent un traitement couplé du problème de sensibilité.

Cette thèse développe des adjoints continus pour des modèles stationnaires à puissance de fission imposée. Les formulations variationnelles et le cadre lagrangien de l’optimisation sous contraintes permettent de dériver systématiquement les équations adjointes couplées et les expressions des sensibilités, en tenant compte de la contrainte de puissance et du problème neutronique aux valeurs propres.

Une boucle de combustible unidimensionnelle simplifiée fournit d’abord un cadre maîtrisé associant diffusion neutronique multigroupe, circulation imposée, transport des précurseurs de neutrons retardés et de chaleur résiduelle, et rétroaction thermique. Les problèmes direct et adjoint sont implémentés en Python par volumes finis. Une résolution adjointe partitionnée traite la singularité du problème neutronique par décalage spectral. Les sensibilités de la réactivité à quelques paramètres scalaires sont comparées à des différences finies.

L’approche est ensuite étendue à une formulation multidimensionnelle couplant diffusion neutronique multigroupe et transport des précurseurs de neutrons retardés aux équations de Navier–Stokes et de la chaleur, avec rétroaction thermique. Une implémentation par éléments finis dans FreeFEM utilise une stabilisation SUPG pour le transport advectif et est testée sur une cavité bidimensionnelle. L’interface variationnelle de FreeFEM permet de transcrire les équations adjointes et les intégrales de sensibilité sous une forme proche de leurs expressions analytiques. Le solveur direct est vérifié par comparaison avec des codes indépendants sur le cas de référence CNRS.

Dans l’application bidimensionnelle, une fois l’état de référence obtenu, une seule résolution adjointe couplée fournit 103 sensibilités de la réactivité aux données nucléaires, aux propriétés des matériaux et aux paramètres de fonctionnement, contre 103 calculs couplés perturbés pour les différences finies progressives. Les écarts relatifs pour les coefficients de diffusion neutronique et les sections efficaces restent inférieurs à 0,06 %. Certaines faibles sensibilités et la vitesse imposée du couvercle présentent des écarts relatifs plus élevés. Ces comparaisons vérifient numériquement l’implémentation des sensibilités couplées et en identifient les limites restantes. L’extension de l’analyse à des réponses telles que le facteur de forme de la puissance et la température maximale élargirait les possibilités d’application en optimisation et en propagation des incertitudes.
