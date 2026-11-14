---
title: "ABM version 4 : analyse des expériences"
subtitle: "Rapport complet, 10 novembre 2026"
lang: fr
---

Analyse des simulations de la branche `v4-experiments`, faite le 10 novembre 2026 pour le
groupe (Jake, Pierre-Loup, Vincent, Ugo). Elle lit chaque expérience du plan (E0 à E6, la
réserve, les tests de robustesse, le criblage de Morris) au regard des hypothèses H1 à H6 de
`docs/design/v4-final-model.md`, et ajoute des simulations complémentaires là où un verdict
n'était pas tranché. La version courte, à la taille des sections 5 et 6 du rapport final, est
`v4-results-short-fr.md`.

Rien n'a été modifié dans le modèle, la spécification ou le registre. Les simulations
complémentaires sont hors du plan enregistré : le groupe décide lesquelles il garde.

Vocabulaire. Le *label coût unitaire* suit la règle du coût unitaire (unit-cost rule), le
*label taux de profit* la règle du taux de profit (profit-rate rule). Une *graine* (seed) est
une simulation. Le *taux plancher* (hurdle) est le taux h que la règle du taux de profit
ajoute à l'amortissement quand elle compare les techniques. Les quatre règles de prix sont
l'*avantage de coût* (cost-edge cutting, règle par défaut), le *prix normal* (normal-price
cutting), la *baisse systématique* (systematic cutting) et la *sous-enchère universelle*
(universal undercutting).

## En bref

- **Les chiffres du plan tiennent.** Chaque tableau des sections 15 à 18 de `v4-plan.md` a
  été recalculé à partir des 150 900 simulations. Un décompte est faux : à r̄ = 0,10, 17
  cellules de E4 sont dans la dérive, et non 15.
- **Le résultat principal est solide.** Aux valeurs par défaut le label coût unitaire gagne
  0,92 des graines (0,91–0,94 sur 2 000 graines), contre 0,50 et 0,50 dans les deux
  contrôles.
- **H1 et H4 sont vérifiées, H1′ est infirmée sous les règles de baisse.** La règle du coût
  unitaire gagne là où seul un meneur de coût baisse son prix (0,92), moins là où toute
  firme en sous-utilisation le baisse (0,76), et perd là où toutes les firmes
  sous-enchérissent (0,23).
- **H2 est vérifiée en partie : l'avantage a une forme en U inversé selon le biais.** Il
  monte de la dérive à β = 0 jusqu'à environ 0,92 pour β entre 1 et 2, puis retombe à 0,77
  à β = 6. Le canal du prix continue de croître ; l'accumulation se retourne contre le
  label coût unitaire.
- **H3 est vérifiée, et plus largement que ne le lisait le plan.** La règle du taux de
  profit gagne sous la sous-enchère universelle, sous la baisse systématique avec
  l'accélérateur, et dans 15 des 130 points du criblage de Morris. Un taux de distribution
  élevé, des installations à longue durée de vie et l'absence d'heures supplémentaires sont
  son terrain.
- **H5 : le résultat est plus faible que lu, et le mécanisme est trouvé.** À λ = 1 le label
  coût unitaire gagne 0,55 sur 1 000 graines (dans la dérive) et 0,72 à 400 périodes
  (au-delà de la dérive) : la sélection ralentit, elle ne s'arrête pas. Le taux plancher
  baisse bien, une fois pondéré par les installations commandées : 0,25 à λ = 0, 0,18 à
  λ = 1.
- **H6 dépend de ce à quoi on la compare.** Le label taux de profit réalise 0,152 sur des
  installations dont il attendait 0,215 : il ne réalise pas le taux qu'il maximise. Mais il
  réalise 0,3 point de plus que le label coût unitaire, et non moins.
- **Le critère de dérive est prudent.** Sur les 45 cellules du plan lues comme dans la
  dérive, 17 diffèrent de leurs contrôles au seuil de 1 %. Sur 1 000 graines trois verdicts
  changent : l'ensemble neutre, les procédés privés et λ = 0,75 sont au-delà de la dérive.
- **Sensibilité.** Autour du défaut le résultat principal tient pour toutes les baisses de
  prix, vitesses d'entrée et durées de vie jusqu'à 10 essayées. Il tombe dans la dérive à
  χ = 4, où la moitié de la demande est perdue, et à un taux de distribution de 0,75.
- **Non tranché.** Pourquoi l'avantage a la taille qu'il a à λ = 1 ; ce que changent les
  procédés privés ; si une industrie plus calme peut passer E0.

## Ce qui a été analysé, et comment

| Source | Simulations | Ce que c'est |
| --- | --- | --- |
| Le plan : E0, E0r, relances, départ homogène, E1 à E4, E6, réserve, robustesse, menu fixe, Morris | 150 900 | `outputs/<nom>/runs.csv`, produits par le groupe sur les commits `d58d9c0` à `9ae5c26` |
| Blocs complémentaires, par le harnais | 47 900 | `outputs/complementary/<bloc>/`, produits pour cette analyse |
| Simulations tracées : chaque commande et chaque entrée | 2 600 | `outputs/complementary/trace/`, 13 cellules de 200 graines |

- **Recalcul.** Chaque part, intervalle et moyenne ci-dessous vient des tables de
  simulations, par `docs/results/scripts/tables.py`, et non de `cells.csv` ou du plan.
  Aucune simulation du plan n'a échoué ; 5 graines sont indécises (4 dans les relances, 1
  dans le criblage).
- **Les mesures sont celles de la proposition.** Une graine est gagnée par le label coût
  unitaire quand il détient plus de la moitié de la capacité à la dernière période. La
  part gagnée a un intervalle de Wilson à 95 %. Elle est *au-delà de la dérive* quand cet
  intervalle est disjoint de ceux des deux contrôles, où les deux labels suivent une même
  règle.
- **Une statistique est ajoutée.** `z` compare la part gagnée à la part groupée des deux
  contrôles (deux proportions, variances non groupées). Elle est donnée à côté du verdict,
  et |z| > 2,58 se lit comme une différence au seuil de 1 %.
- **Les égalités sont exclues de toutes les parts.** Sous la sous-enchère universelle 6 à
  10 % des graines finissent à égalité exacte, et 166 sur 500 quand la réserve est toujours
  libérée sous cette règle.
- **Les simulations complémentaires utilisent le modèle tel qu'il est.** Elles ne changent
  que des paramètres et des options de `parameters.py`, par `experiments.harness`. Le code
  du modèle de l'arbre de travail a redonné les simulations enregistrées, à 12 décimales,
  sur 24 simulations de E1.
- **Les traces lisent, elles ne décident pas.** `trace_orders.py` fait avancer le modèle
  comme le fait le visualiseur et lit les firmes entre deux étapes.

| Bloc | Cellules | Graines | Pourquoi |
| --- | --- | --- | --- |
| `defaults` | La cellule par défaut | 2 000 | Le résultat principal, et le centrage des contrôles |
| `lambda` | λ = 0,75 et 1, règle par défaut | 1 000 | E3 les lisait dans la dérive sur 200 graines |
| `drift` | Ensemble neutre ; procédés privés ; accélérateur | 1 000 | Trois cellules au bord de la dérive |
| `bias` | β = 0 ; 0,25 ; 0,5 ; 1 ; 2 ; 3 ; 4 ; 6 | 500 | La forme de H2 |
| `horizon` | 400 périodes, à λ = 0 et 1 | 500 | 200 périodes suffisent-elles ? |
| `oat` | χ, distribution, baisse de prix, vitesse d'entrée, durée de vie, un à la fois | 300 | Sensibilité autour du défaut |
| `gate` | E0 à une vitesse d'entrée de 1 et 2 | 50 | Une industrie plus calme passe-t-elle E0 ? |

**Les contrôles sont centrés.** Sur 2 000 graines aux valeurs par défaut les deux contrôles
donnent 0,497 et 0,504. Les 500 premières graines, celles de E1, donnaient 0,462 et 0,457 :
un hasard de graines, que toutes les cellules du plan partagent puisqu'elles réutilisent
les mêmes graines. Sur les 542 groupes de contrôle du plan (93 045 simulations décidées) la
part groupée est 0,494 et 6,3 % des groupes sortent de la bande à 95 %, où l'on en attend
5 %. Les groupes ne sont pas indépendants : c'est un étalonnage, pas un test.

## E0 et E0r : la porte

E0 simule des populations à une seule règle sans progrès technique, sur 50 graines, et lit
les périodes 20 à 199. Chaque cellule donne la population tout coût unitaire et la
population tout taux de profit.

| Règle de prix | Graines sur 50 qui passent | Capacité sur demande, moyenne (étendue dans une simulation) | Prix sur prix de production | Croisements | Taux des installations neuves | Demande perdue |
| --- | --- | --- | --- | --- | --- | --- |
| Avantage de coût (défaut) | 50 / 49 | 1,08 (0,70–1,39) / 1,09 (0,70–1,43) | 0,99 / 0,99 | 24,5 / 23,5 | 0,159 / 0,158 | 0,003 / 0,003 |
| Prix normal | 50 / 50 | 1,07 (0,71–1,34) / 1,07 (0,70–1,35) | 0,98 / 0,99 | 25,8 / 26,6 | 0,158 / 0,158 | 0,003 / 0,003 |
| Baisse systématique | 0 / 0 | 0,91 (0,10–2,13) / 0,90 (0,15–2,00) | 1,11 / 1,05 | 21,4 / 24,2 | 0,245 / 0,213 | 0,160 / 0,130 |
| Sous-enchère universelle | 46 / 43 | 0,93 (0,33–1,30) / 0,92 (0,29–1,31) | 0,95 / 0,96 | 21,7 / 23,1 | 0,151 / 0,152 | 0,067 / 0,077 |

- **La porte est ouverte.** À la règle par défaut E0 tient : le prix gravite autour du prix
  de production (price of production), qu'il croise 24 fois par simulation, les
  installations neuves gagnent le taux général (0,159 contre 0,16) et 0,3 % de la demande
  est perdue.
- **Deux règles ne donnent pas une industrie qui fonctionne.** La baisse systématique
  échoue dans toutes les graines (13 à 16 % de la demande perdue). La sous-enchère
  universelle est sous le seuil (46 et 43 graines, où il en faut 45 dans les deux).
- **E0 teste la gravitation, pas l'industrie des expériences.** Avec tirages, aucune graine
  sur 500 ne passe au défaut, ni dans les contrôles ni dans la population mixte.

| Avec tirages, règle par défaut, 500 graines, périodes 20 à 199 | Mixte | Tout coût unitaire | Tout taux de profit |
| --- | --- | --- | --- |
| Périodes où une firme affichant le prix le plus bas a le coût unitaire le plus bas | 0,65 | 0,68 | 0,73 |
| Prix sur prix de production | 0,98 | 0,99 | 0,99 |
| Capacité sur demande, moyenne (étendue dans une simulation) | 0,93 (0,29–1,49) | 0,93 (0,32–1,40) | 0,95 (0,33–1,54) |
| Demande perdue | 0,076 | 0,077 | 0,066 |
| Prix le plus haut sur prix de production | 1,89 | 1,85 | 1,77 |

- **La ligne qui échoue est le meneur de prix** : avec tirages la firme qui affiche le prix
  le plus bas est le meneur de coût deux périodes sur trois. Le plan a trouvé que c'est
  sinon un entrant trois fois sur cinq (30 simulations du visualiseur ; non recalculé ici).
- **L'industrie des expériences est turbulente.** Dans une simulation moyenne la capacité
  tombe à 0,29 de la demande et le prix atteint 1,9 fois le prix de production (figure 1).

![Figure 1. Une simulation aux valeurs par défaut (graine 0), et la même industrie sans progrès technique. Figure du groupe, `figures/fig2_typical_run.py` (légendes en anglais).](img/fig2_typical_run.png){width=78%}

**E0r : un autre taux général, sur le menu mis à l'échelle.**

| r̄ | Graines sur 50 qui passent E0 | Part gagnée, avec tirages | Contrôles | Demande perdue, mixte | Procédés gardés, label coût unitaire / taux de profit |
| --- | --- | --- | --- | --- | --- |
| 0,16 | 50 / 49 | 0,92 (0,90–0,94) | 0,46 et 0,46 | 0,069 | 0,41 / 0,31 |
| 0,10 | 50 / 50 | 0,80 (0,76–0,83) | 0,49 et 0,53 | 0,084 | 0,29 / 0,20 |
| 0,05 | 48 / 50 | 0,59 (0,55–0,63), dans la dérive | 0,53 et 0,49 | 0,285 | 0,06 / 0,04 |

- **0,10 garde le résultat ; 0,05 ne donne pas une industrie qui fonctionne avec tirages.**
  À 0,05 la population mixte perd 28 % de la demande. Sa part gagnée est dans la dérive
  selon le critère et 8 points au-dessus des contrôles (z = 2,9).
- **Les taux ne sont pas comparés à progrès technique égal.** Avec β maintenu à 1,5 le
  label coût unitaire garde 41 % de ses procédés à 0,16, 29 % à 0,10 et 6 % à 0,05. On ne
  peut pas distinguer la baisse du résultat avec r̄ du ralentissement du progrès technique.
- **Le menu fixe donne la même chose à 0,10** : 0,83 (0,80–0,86), et E0 dans 50 et 49
  graines.

## E1 : quelle règle gagne, selon la règle de prix (H1, H1′, H4)

Population mixte aux valeurs par défaut, 500 graines (2 000 pour la deuxième ligne).

| Règle de prix | Part gagnée | Contrôles | Part finale de capacité | Variation de la part des ventes : prix ; entrées et sorties | Taux réalisés, coût unitaire / taux de profit | Demande perdue |
| --- | --- | --- | --- | --- | --- | --- |
| Avantage de coût (défaut) | 0,92 (0,90–0,94) | 0,46 et 0,46 | 0,86 | +0,21 ; +0,16 | 0,148 / 0,151 | 0,069 |
| La même, 2 000 graines | 0,92 (0,91–0,94) | 0,50 et 0,50 | 0,85 | +0,22 ; +0,15 | 0,149 / 0,151 | 0,070 |
| Prix normal | 0,92 (0,89–0,94) | 0,47 et 0,48 | 0,86 | +0,21 ; +0,16 | 0,149 / 0,152 | 0,073 |
| Baisse systématique | 0,76 (0,72–0,80) | 0,47 et 0,51 | 0,75 | +0,05 ; +0,20 | 0,164 / 0,156 | 0,111 |
| Sous-enchère universelle | 0,23 (0,19–0,27) | 0,50 et 0,51 | 0,45 | 0,00 ; −0,03 | 0,133 / 0,135 | 0,032 |

- **H1 est vérifiée.** Là où seul un meneur de coût peut baisser son prix, le label coût
  unitaire gagne 0,92 des graines. Il gagne 0,21 du marché par le prix et 0,16 par les
  entrées et sorties, et finit avec 0,86 de la capacité.
- **H1′ est infirmée sous les trois règles de baisse et tient sous la sous-enchère
  universelle.** Là le prix ne déplace aucune part (0,00) et le label taux de profit gagne
  0,77 des graines.
- **H4 est vérifiée** : 0,92, 0,76 et 0,23 à mesure que davantage de firmes peuvent
  baisser. L'avantage de coût et le prix normal donnent la même industrie.
- **Gagner n'a pas le même sens sous chaque règle.** Au défaut un label domine (plus de 0,9
  de la capacité, définitivement) dans 59 % des graines : le label coût unitaire dans
  58,8 %, le label taux de profit dans 0,4 %. Sous la sous-enchère universelle aucune
  graine sur 500 ne finit en domination : le label taux de profit gagne la plupart des
  graines avec 0,55 de la capacité en moyenne.
- **« La firme au coût le plus bas fixe le prix » tient deux périodes sur trois.** Le
  rapport devrait dire que le prix se fixe aux coûts les plus bas, comme le propose le
  plan.

## E2 : le biais du progrès technique (H2)

**Les quatre règles de prix, 200 graines** (une part entre parenthèses est dans la dérive).

| Cellule | Avantage de coût | Prix normal | Baisse systématique | Sous-enchère universelle |
| --- | --- | --- | --- | --- |
| β = 0 | (0,52) | (0,55) | 0,39 | (0,50) |
| β = 0,5 | 0,89 | 0,91 | 0,77 | (0,36) |
| β = 1,5 | 0,93 | 0,94 | 0,78 | 0,21 |
| β = 3 | 0,82 | 0,88 | (0,59) | 0,17 |
| Ensemble neutre | (0,66) | (0,66) | (0,59) | (0,52) |
| Sans tirages | 0,98 | 0,97 | 0,72 | (0,39) |

**La règle par défaut sur neuf niveaux, 500 graines** (2 000 à β = 1,5 ; figure 2).

| β | Part gagnée | Variation de la part des ventes par le prix | Variation de la part de capacité par l'accumulation | Taux réalisé, label coût unitaire moins label taux de profit | Procédés gardés, coût unitaire / taux de profit |
| --- | --- | --- | --- | --- | --- |
| 0 | 0,51 (0,47–0,56), dans la dérive | 0,00 | 0,00 | 0,000 | 1,00 / 1,00 |
| 0,25 | 0,74 (0,70–0,77) | +0,11 | +0,16 | +0,001 | 0,91 / 0,74 |
| 0,5 | 0,88 (0,85–0,91) | +0,17 | +0,28 | 0,000 | 0,75 / 0,59 |
| 1 | 0,92 (0,90–0,94) | +0,21 | +0,34 | +0,002 | 0,53 / 0,43 |
| 1,5 | 0,92 (0,91–0,94) | +0,22 | +0,32 | −0,003 | 0,41 / 0,31 |
| 2 | 0,91 (0,89–0,94) | +0,22 | +0,31 | −0,004 | 0,33 / 0,24 |
| 3 | 0,81 (0,77–0,84) | +0,21 | +0,20 | −0,010 | 0,23 / 0,15 |
| 4 | 0,81 (0,77–0,84) | +0,22 | +0,16 | −0,014 | 0,17 / 0,10 |
| 6 | 0,77 (0,73–0,81) | +0,24 | +0,11 | −0,017 | 0,10 / 0,05 |

![Figure 2. Le biais du progrès technique à la règle par défaut. Bloc complémentaire `bias`, 500 graines par niveau.](img/figA_bias_fr.png){width=92%}

- **H2 est vérifiée en partie : l'avantage demande des techniques sur lesquelles les règles
  divergent, et il est le plus grand pour un biais modéré.** À β = 0 chaque procédé
  économise du coût opératoire sans coût en capital, les deux règles les gardent tous, et
  l'issue est dans la dérive. La part gagnée monte à 0,91–0,92 entre β = 1 et 2 et retombe
  à 0,77 à β = 6.
- **Pourquoi elle se retourne.** Le gain par le prix croît avec le biais d'un bout à
  l'autre (+0,11 à +0,24). Le gain par l'accumulation culmine à β = 1 (+0,34) et retombe à
  +0,11 : le label coût unitaire garde des procédés qui coûtent toujours plus de capital,
  et son taux réalisé prend 1,7 point de retard.
- **Ce qu'ajoutent les traces.** Quand β passe de 0,5 à 6, les installations du label taux
  de profit économisent 7 %, puis 29 % de capital par rapport au choix de la règle du coût
  unitaire, alors que leur surcoût unitaire reste entre 4 et 8 %. Elles réalisent 0,147,
  puis 0,163 ; celles du label coût unitaire réalisent 0,147 d'un bout à l'autre.
- **Le biais n'est pas nécessaire : une divergence l'est.** Avec l'ensemble neutre le
  label coût unitaire gagne 0,66 (0,63–0,68) sur 1 000 graines, au-delà de la dérive, là
  où 200 graines le lisaient dans la dérive. Les règles divergent alors sur 35 % des
  commandes du label taux de profit.
- **Sans tirages le menu initial décide** : 0,98, puisque chaque commande du label taux de
  profit est plus chère. Le départ homogène n'enlève pas ce menu (0,99), comme le dit le
  plan.
- **Sous la sous-enchère universelle le biais joue pour le label taux de profit** : 0,50,
  0,36, 0,21 et 0,17 quand β monte. Une cellule reste inexpliquée : sous la baisse
  systématique à β = 0 le label taux de profit gagne (0,39, z = −3,4), là où les règles ne
  devraient pas différer.

## E3 : le prix d'évaluation (H5)

**Les trois règles de prix, 200 graines** : la part gagnée, puis le taux plancher du label
taux de profit en moyenne sur les périodes et les firmes.

| λ | Avantage de coût | Baisse systématique | Sous-enchère universelle |
| --- | --- | --- | --- |
| 0 | 0,93 ; 0,170 | 0,78 ; 0,171 | 0,21 ; 0,142 |
| 0,25 | 0,86 ; 0,174 | (0,63) ; 0,174 | 0,17 ; 0,152 |
| 0,5 | 0,83 ; 0,178 | (0,40) ; 0,176 | 0,18 ; 0,162 |
| 0,75 | (0,62) ; 0,181 | 0,17 ; 0,176 | 0,15 ; 0,172 |
| 1 | (0,61) ; 0,183 | 0,12 ; 0,174 | 0,13 ; 0,183 |

**La règle par défaut sur plus de graines et une simulation plus longue.**

| Cellule | Graines | Part gagnée | Contrôles | Verdict | Domination du label coût unitaire / taux de profit |
| --- | --- | --- | --- | --- | --- |
| λ = 0, 200 périodes | 2 000 | 0,92 (0,91–0,94) | 0,50 et 0,50 | Au-delà de la dérive | 0,59 / 0,00 |
| λ = 0,75, 200 périodes | 1 000 | 0,62 (0,58–0,65) | 0,47 et 0,50 | Au-delà de la dérive | 0,22 / 0,08 |
| λ = 1, 200 périodes | 1 000 | 0,55 (0,52–0,58) | 0,47 et 0,51 | Dans la dérive ; z = 3,0 | 0,18 / 0,12 |
| λ = 0, 400 périodes | 500 | 0,97 (0,95–0,98) | 0,48 et 0,46 | Au-delà de la dérive | 0,82 / 0,00 |
| λ = 1, 400 périodes | 500 | 0,72 (0,68–0,76) | 0,48 et 0,52 | Au-delà de la dérive | 0,42 / 0,13 |

- **Le résultat de H5 est vérifié, avec deux corrections.** Jugé au prix de production
  l'avantage se réduit : 0,92 à λ = 0, 0,55 à λ = 1. Mais il est encore au-delà de la
  dérive à λ = 0,75 sur 1 000 graines, et à λ = 1 c'est une affaire de temps : 0,55 après
  200 périodes, 0,72 après 400. À λ = 1, 69 % des graines n'ont pas de domination à 200
  périodes.
- **Sous la baisse systématique le résultat s'inverse** : 0,78 à λ = 0, 0,12 à λ = 1. Sous
  la sous-enchère universelle λ change peu de chose (0,21 à 0,13).

**Le mécanisme.** Le plan lisait le mécanisme comme non vérifié, parce que le taux plancher
moyen monte avec λ (0,170 à 0,183). Cette moyenne porte sur toutes les firmes et toutes les
périodes. Pondéré par les installations commandées, le taux plancher baisse (figure 3 ; 200
graines tracées par cellule, commandes et entrées).

| Cellule | Taux plancher : moyenne sur les périodes et les firmes | Taux plancher à ses commandes (dispersion) | Ses installations : coût unitaire plus cher de | Capital moins cher de | Taux réalisés des installations commandées, coût unitaire / taux de profit |
| --- | --- | --- | --- | --- | --- |
| Avantage de coût, λ = 0 | 0,170 | 0,249 (0,185) | 8,2 % | 18,9 % | 0,149 / 0,152 |
| Avantage de coût, λ = 0,5 | 0,178 | 0,216 (0,092) | 5,2 % | 17,0 % | 0,147 / 0,155 |
| Avantage de coût, λ = 1 | 0,183 | 0,181 (0,027) | 2,3 % | 13,1 % | 0,153 / 0,159 |
| Baisse systématique, λ = 0 | 0,171 | 0,309 (0,269) | 11,2 % | 20,4 % | 0,166 / 0,159 |
| Baisse systématique, λ = 1 | 0,174 | 0,173 (0,021) | 1,5 % | 8,8 % | 0,162 / 0,181 |
| Sous-enchère universelle, λ = 0 | 0,142 | 0,148 (0,019) | 2,0 % | 11,1 % | 0,134 / 0,136 |
| Sous-enchère universelle, λ = 1 | 0,183 | 0,184 (0,025) | 2,3 % | 14,4 % | 0,133 / 0,135 |

![Figure 3. Le prix d'évaluation à la règle par défaut : la part gagnée, le taux plancher du label taux de profit, et ce que coûtent ses installations par rapport au choix de la règle du coût unitaire.](img/figB_lambda_fr.png){width=92%}

- **À son propre prix la règle du taux de profit achète en haut du cycle.** À λ = 0 le
  label passe 47 % de ses commandes quand le prix est au-dessus du prix de production. Son
  taux plancher est alors de 0,39, plus de deux fois le taux général, et les installations
  qu'il achète sont 15 % plus chères en coût unitaire que la technique la moins chère. Ses
  autres commandes, passées en guerre de prix, se font à 0,14 et sont 3 % plus chères.
- **Au prix de production elle achète la même chose à chaque phase** : un taux plancher de
  0,18, des installations 2 % plus chères en coût unitaire et 13 % moins chères en capital.
- **Le taux plancher tombe donc bien à r̄ ou juste au-dessus, là où il compte** : de 0,25 à
  0,18 aux commandes. Le mécanisme de H5 est vérifié sur cette mesure, et la moyenne le
  cachait.
- **Ce qui change, c'est l'accumulation, pas le prix.** Le label coût unitaire gagne
  autant par le prix à λ = 1 qu'à λ = 0 (+0,18 contre +0,22). Son gain par l'accumulation
  passe de +0,32 à −0,12, et par les entrées et sorties de +0,15 à −0,11.
- **Les trois règles de prix se lisent d'une seule façon.** Sous une règle de baisse, un
  taux plancher proche de r̄ est le meilleur cas pour la règle du taux de profit : du
  capital bon marché, pour un surcoût assez faible pour suivre une guerre de prix. Là où λ
  abaisse le taux plancher aux commandes (avantage de coût, baisse systématique) le label
  taux de profit gagne du terrain. Sous la sous-enchère universelle λ le relève (0,148 à
  0,184), toutes les firmes affichent un seul prix, et un taux plancher plus haut économise
  plus de capital sans rien coûter en ventes.
- **Ce qui n'est pas montré.** λ change le prix d'évaluation et rien d'autre : le taux
  plancher est le seul chemin. Aucune cellule ne sépare son niveau aux commandes de sa
  dispersion entre firmes, le candidat du plan : les deux s'effondrent ensemble à λ = 1.

## E4 : où chaque règle gagne (H3)

200 graines par cellule ; une part entre parenthèses est dans la dérive (figure 4).

| Règle de prix, règle d'investissement | r̄ = 0,16, g = 0 | r̄ = 0,16, g = 1 % | r̄ = 0,10, g = 0 | r̄ = 0,10, g = 1 % |
| --- | --- | --- | --- | --- |
| *Ensemble biaisé à la Marx* | | | | |
| Avantage de coût, autofinancement | 0,93 | 0,96 | 0,78 | 0,93 |
| Avantage de coût, accélérateur | (0,59) | 0,78 | (0,54) | (0,52) |
| Baisse systématique, autofinancement | 0,78 | (0,55) | (0,58) | (0,56) |
| Baisse systématique, accélérateur | 0,11 | 0,12 | 0,29 | 0,33 |
| Sous-enchère universelle, autofinancement | 0,21 | 0,23 | 0,34 | (0,37) |
| Sous-enchère universelle, accélérateur | 0,12 | 0,30 | (0,32) | (0,43) |
| *Règle des catégories* | | | | |
| Avantage de coût, autofinancement | 0,79 | 0,77 | (0,68) | 0,77 |
| Avantage de coût, accélérateur | (0,63) | 0,77 | (0,48) | (0,55) |
| Baisse systématique, autofinancement | (0,57) | 0,30 | (0,43) | (0,43) |
| Baisse systématique, accélérateur | 0,16 | 0,27 | 0,34 | (0,42) |
| Sous-enchère universelle, autofinancement | (0,30) | 0,34 | (0,41) | (0,37) |
| Sous-enchère universelle, accélérateur | 0,18 | 0,35 | (0,35) | (0,48) |

![Figure 4. Les 48 cellules de E4. Figure du groupe, `figures/fig4_heatmaps.py` (légendes en anglais).](img/fig4_heatmaps.png){width=92%}

| Facteur | Niveau | Moyenne, sur ses cellules, de la part gagnée moins la moyenne des contrôles |
| --- | --- | --- |
| Règle de prix | Avantage de coût ; baisse systématique ; sous-enchère universelle | +0,22 ; −0,11 ; −0,18 |
| Règle d'investissement | Autofinancement ; accélérateur | +0,06 ; −0,11 |
| Croissance de la demande | 0 ; 1 % | −0,04 ; 0,00 |
| Taux général | 0,16 ; 0,10 | −0,03 ; −0,02 |
| Progrès technique | Ensemble biaisé à la Marx ; règle des catégories | −0,01 ; −0,03 |

- **La règle de prix vient en premier, la règle d'investissement en second.** Le label
  coût unitaire gagne au-delà de la dérive dans 9 des 16 cellules sous l'avantage de coût
  et dans aucune des 16 sous la sous-enchère universelle.
- **H3 est vérifiée.** Le label taux de profit gagne au-delà de la dérive là où la
  sélection passe par l'accumulation : sous la sous-enchère universelle à 0,16, et sous la
  baisse systématique avec l'accélérateur (0,11 et 0,12). Dans ces cellules le label coût
  unitaire perd 0,17 à 0,30 de capacité par l'accumulation, là où il en gagne 0,32 au
  défaut (figure 5).
- **Le terrain de la règle du coût unitaire est étroit** : l'avantage de coût avec
  autofinancement (0,77 à 0,96 dans sept cellules sur huit). Sous l'accélérateur au défaut
  elle gagne 0,60 (0,57–0,64) sur 1 000 graines : au-delà de la dérive, avec un quart de
  l'avantage restant.
- **Sur les 48 cellules le label taux de profit gagne plus souvent.** Au seuil de 1 % le
  label coût unitaire gagne 11 cellules, le label taux de profit 21, et 16 ne montrent pas
  de différence.
- **À 0,10 la carte s'efface** : 17 cellules sur 24 sont dans la dérive, contre 5 à 0,16.

![Figure 5. Par quel canal le label coût unitaire gagne ou perd, dans les douze cellules biaisées à la Marx de E4 à r̄ = 0,16. Figure du groupe, `figures/fig5_decomposition.py` (légendes en anglais).](img/fig5_decomposition.png){width=92%}

## E5 et les traces : canaux et taux réalisés (H6)

- **Les décompositions.** Sous l'avantage de coût le label coût unitaire gagne par le prix
  dans chaque cellule (+0,17 à +0,24). Sous la sous-enchère universelle le prix ne déplace
  rien et le label perd par l'accumulation. Le rationnement ne déplace aucune part nulle
  part.
- **La régression du plan tient.** Dans les 9 600 simulations mixtes de E4, avec un effet
  par cellule, l'écart de taux réalisés (label coût unitaire moins label taux de profit)
  baisse de 0,024 (erreur type 0,003) par unité de la part des commandes du label taux de
  profit qui ne sont pas les moins chères. Il est de −0,069 sous l'ensemble biaisé à la
  Marx et de 0,001 sous la règle des catégories.

**H6 a deux lectures, et elles donnent des verdicts opposés.** L'hypothèse dit que
l'adoptant du taux de profit ne réalise pas le taux qu'il maximise. Le plan l'a testée
entre labels. Les traces permettent l'autre lecture : chaque installation contre ce que
son acheteur attendait.

| Règle par défaut, installations commandées pendant la simulation (200 graines) | Attendu à la commande | Réalisé sur sa durée de vie |
| --- | --- | --- |
| Label taux de profit, λ = 0, toutes les installations | 0,215 | 0,152 |
| — commandées avec le prix au-dessus du prix de production (47 %) | 0,343 | 0,132 |
| — commandées en guerre de prix (53 %) | 0,143 | 0,163 |
| Label coût unitaire, λ = 0, toutes les installations (taux à son propre prix) | 0,187 | 0,149 |
| Label taux de profit, λ = 1, toutes les installations | 0,180 | 0,159 |
| Label coût unitaire, λ = 1, toutes les installations | 0,159 | 0,153 |

![Figure 6. Ce que les installations devaient gagner à la commande, et ce qu'elles ont réalisé, par label et par phase du cycle de prix (commandes de l'étape 5).](img/figC_rates_fr.png){width=88%}

- **Contre sa propre attente, H6 est vérifiée.** À λ = 0 les installations du label taux
  de profit réalisent 0,152 là où la règle comptait sur 0,215. Les installations achetées
  en haut du cycle ont été choisies pour un taux de 0,34 et réalisent 0,13, le plus bas de
  l'industrie.
- **Contre l'autre label, H6 n'est pas vérifiée au défaut.** Le label taux de profit
  réalise 0,151 et le label coût unitaire 0,149 : un écart de −0,0026 (−0,0034 à −0,0018)
  sur 2 000 graines. L'affirmation de Shaikh selon laquelle le coût le plus bas a le taux
  soutenable le plus élevé sous la baisse des prix (2016, tableau 7.3, ligne 5) ne tient
  pas dans ces simulations.
- **Le signe de l'écart entre labels dépend du réglage.** Le label coût unitaire réalise
  plus là où les guerres de prix sont plus dures : sous la baisse systématique (+0,008),
  avec un pas de pénurie de 0,5 (+0,011), avec une baisse de prix de 0,035 ou 0,05 (+0,015
  et +0,038), et à r̄ = 0,10 (+0,012). Il réalise moins au défaut, et toujours moins quand
  le biais grandit (−0,017 à β = 6).
- **Les meilleures installations de l'industrie sont les commandes de guerre de prix du
  label taux de profit** : achetées à un taux plancher de 0,14, 3 % plus chères en coût
  unitaire et 15 % moins chères en capital, elles réalisent 0,163.

## E6 : l'invasion

Dix firmes sur D1, dont une du label mutant, 500 graines. Le contrôle met le mutant sur la
règle des résidents.

| Règle de prix | Mutant | Part finale de capacité : mixte ; contrôle | Finit au-dessus de 0,10 : mixte ; contrôle | Éteint |
| --- | --- | --- | --- | --- |
| Avantage de coût | Firme coût unitaire parmi des firmes taux de profit | 0,33 ; 0,10 | 0,86 ; 0,39 | 0,04 |
| Avantage de coût | Firme taux de profit parmi des firmes coût unitaire | 0,003 ; 0,10 | 0,01 ; 0,38 | 0,96 |
| Sous-enchère universelle | Firme coût unitaire parmi des firmes taux de profit | 0,10 ; 0,10 | 0,37 ; 0,41 | 0,00 |
| Sous-enchère universelle | Firme taux de profit parmi des firmes coût unitaire | 0,17 ; 0,10 | 0,87 ; 0,38 | 0,00 |

- **Sous l'avantage de coût la règle du coût unitaire envahit et résiste à l'invasion.**
  Une firme coût unitaire triple sa part ; une firme taux de profit est éliminée dans 96 %
  des graines.
- **Sous la sous-enchère universelle la règle du taux de profit envahit, lentement** : de
  0,10 à 0,17 en 200 périodes, et aucune firme n'est éliminée. Cela confirme H1 et H1′ par
  l'autre côté.

## Analyse de sensibilité

### La réserve d'amortissement

| Réserve | Graines sur 50 qui passent E0 | Part gagnée, règle par défaut | Part gagnée, sous-enchère universelle | Taux réalisés au défaut |
| --- | --- | --- | --- | --- |
| Libérée si r_new ≥ r̄ (défaut) | 50 / 49 | 0,92 | 0,23 | 0,148 / 0,151 |
| Toujours libérée | 0 / 0 | 0,80 (0,76–0,83) | (0,56) | 0,009 / 0,009 |
| Jamais libérée | 50 / 33 | (0,39), z = −3,5 | 0,15 (0,12–0,19) | 0,241 / 0,228 |

- **La réserve fixe le taux de profit** : 1 % quand elle est toujours libérée, 23 à 24 %
  quand elle ne l'est jamais. Toujours libérée, le prix ne croise jamais le prix de
  production.
- **Le résultat principal demande une réserve qui revient.** Jamais libérée, le label taux
  de profit gagne 0,61 des graines à la règle par défaut : dans la dérive selon le
  critère, à 9 points des contrôles. Les fonds sont alors rares et les installations les
  moins chères l'emportent, comme sous H3.

### Les tests de robustesse

| Test | Cellule | Part gagnée | Base | Verdict |
| --- | --- | --- | --- | --- |
| Sans heures supplémentaires | Avantage de coût | 0,77 | 0,92 | Plus faible ; E0 dans 26 et 27 graines |
| | Prix normal | 0,74 | 0,92 | Plus faible ; E0 dans 50 et 50 |
| | Baisse systématique | (0,47) | 0,76 | Dans la dérive ; E0 dans aucune graine |
| | Sous-enchère universelle | 0,07 | 0,23 | Le label taux de profit gagne davantage |
| Entrant au prix le plus bas | Défaut | 0,93 | 0,92 | Identique ; E0 dans aucune graine |
| Pas de pénurie de 0,5 | Défaut ; accélérateur | 0,94 ; 0,78 | 0,92 ; 0,63 | Identique ; plus fort |
| Parent de l'entrant tiré à égalité | Défaut ; universelle | 0,90 ; 0,21 | 0,92 ; 0,23 | Identique |
| Plancher au coût opératoire | Défaut ; universelle | 0,93 ; 0,23 | 0,92 ; 0,23 | Identique |
| Mise au rebut au coût unitaire | Défaut et les 12 cellules Marx de E4 | À 0,04 près de la base | | Aucun verdict ne change |
| Procédés privés | Défaut, 200 graines | (0,62) | 0,92 | Dans la dérive |
| | Défaut, 1 000 graines | 0,63 (0,60–0,66) | 0,92 | Plus faible, au-delà de la dérive |
| 12 et 30 firmes | Défaut | 0,97 ; 0,98 | 0,92 | Plus fort |
| | Avantage de coût, accélérateur, g = 1 % | 0,89 ; 0,95 | 0,78 | Plus fort |
| | Universelle, accélérateur, g = 1 % | 0,32 ; (0,41) | 0,30 | Une cellule dans la dérive |

- **Un test change la taille du résultat : la diffusion des procédés.** Quand les procédés
  restent privés le label coût unitaire gagne 0,63, au-delà de la dérive sur 1 000
  graines. Il gagne alors 0,05 du marché par le prix, contre 0,22 au défaut, et
  l'industrie est plus heurtée (11 % de la demande perdue). La raison n'est pas établie.
- **Cinq tests ne changent rien** : le prix de l'entrant (pour le résultat principal), le
  pas de pénurie, le parent de l'entrant, le plancher et le coût de mise au rebut.
- **Plus de firmes renforcent le résultat** : 0,97 avec 12 firmes et 0,98 avec 30.

### Le criblage de Morris

Douze paramètres, 10 trajectoires sur une grille à 4 niveaux : 130 points de 100 graines
dans les trois populations. μ* est l'effet absolu moyen du déplacement d'un paramètre sur
toute sa plage, mesuré sur la part gagnée moins la moyenne des contrôles ; μ est l'effet
signé moyen (figure 7).

| Paramètre | μ* (intervalle à 95 %) | μ | σ | Écart moyen à son niveau le plus bas et le plus haut |
| --- | --- | --- | --- | --- |
| Intensité de sélection χ | 0,42 (0,23–0,60) | +0,28 | 0,45 | 0,21 ; 0,12 |
| Taux de distribution d | 0,37 (0,15–0,59) | −0,34 | 0,39 | 0,32 ; −0,06 |
| Baisse de prix c | 0,35 (0,22–0,48) | +0,26 | 0,34 | 0,20 ; 0,13 |
| Vitesse d'entrée θ | 0,21 (0,11–0,31) | −0,15 | 0,23 | 0,26 ; 0,06 |
| Durée de vie T | 0,21 (0,11–0,31) | −0,14 | 0,23 | 0,37 ; 0,05 |
| Biais β | 0,19 (0,08–0,30) | −0,19 | 0,20 | 0,14 ; 0,04 |
| Taille d'installation S | 0,17 (0,09–0,25) | +0,03 | 0,22 | |
| Pas de pénurie | 0,14 (0,07–0,22) | +0,01 | 0,20 | 0,05 ; 0,24 |
| Limite d'heures supplémentaires | 0,12 (0,08–0,16) | +0,05 | 0,14 | −0,09 ; 0,38 |
| Pas de procédé A | 0,11 (0,03–0,19) | +0,01 | 0,17 | |
| Probabilité de tirage π | 0,08 (0,04–0,12) | −0,06 | 0,08 | |
| Mutation μ | 0,04 (0,02–0,05) | −0,01 | 0,04 | |

![Figure 7. Le criblage de Morris. Figure du groupe, `figures/fig6_morris.py` (légendes en anglais).](img/fig6_morris.png){width=100%}

- **Le résultat principal dépend de la façon dont le marché sélectionne et de ce que les
  firmes retiennent** plus que du progrès technique : χ, le taux de distribution et la
  baisse de prix viennent en tête ; le biais, le pas de procédé et la probabilité de
  tirage sixième, dixième et onzième. Le classement du plan est confirmé.
- **Chaque grand effet vient avec un σ aussi grand que μ\*** : l'effet d'un paramètre
  dépend des autres, et aucune direction unique ne décrit χ ou la baisse de prix.
- **Sur la grille la règle du coût unitaire gagne environ la moitié des points.** Elle
  gagne au-delà de la dérive dans 62 points sur 130 et la règle du taux de profit dans 15 ;
  53 sont dans la dérive. Au seuil de 1 % les décomptes sont 72, 19 et 39.
- **Les points de la règle du taux de profit ont un profil.** Sur ses 19 points au seuil
  de 1 %, tous ont un taux de distribution de 0,58 ou 0,75, 16 une durée de vie de 15 ou
  19, et 17 un biais de 2,2 ou 3. Des fonds rares, des installations durables et lourdes en capital : le
  terrain de H3.
- **Beaucoup de points ne sont pas une industrie qui fonctionne.** En moyenne 11 % de la
  demande est perdue et 0,67 des lignes de E0 tiennent. Là où au plus 10 % est perdu (86
  points) l'écart moyen est de 0,22 ; ailleurs il est de 0,06.
- **Limites.** Dix trajectoires donnent des intervalles larges : les trois premiers et les
  deux derniers paramètres sont classés fermement, le milieu ne l'est pas. Les niveaux ne
  sont pas équilibrés entre les points : la dernière colonne décrit, elle n'estime pas.

### Un paramètre à la fois autour du défaut

300 graines par cellule (figure 8). Le défaut est en gras.

| Paramètre | Niveaux | Part gagnée | Demande perdue |
| --- | --- | --- | --- |
| Intensité de sélection χ | 0,25 ; 0,5 ; **1** ; 2 ; 4 | 0,88 ; 0,95 ; **0,92** ; 0,77 ; (0,53) | 0,07 ; 0,07 ; **0,07** ; 0,15 ; 0,50 |
| Taux de distribution d | 0,25 ; **0,5** ; 0,75 | 0,98 ; **0,92** ; (0,53) | 0,06 ; **0,07** ; 0,12 |
| Baisse de prix c | 0,01 ; **0,02** ; 0,035 ; 0,05 | 0,86 ; **0,92** ; 0,89 ; 0,85 | 0,02 ; **0,07** ; 0,13 ; 0,18 |
| Vitesse d'entrée θ | 1 ; **5** ; 10 | 0,93 ; **0,92** ; 0,93 | 0,02 ; **0,07** ; 0,09 |
| Durée de vie T | 7 ; **10** ; 15 | 0,93 ; **0,92** ; 0,78 | 0,08 ; **0,07** ; 0,06 |

![Figure 8. Un paramètre à la fois autour du défaut : la part gagnée par le label coût unitaire, et la demande perdue.](img/figD_oat_fr.png){width=92%}

- **Autour du défaut le résultat principal résiste à la baisse de prix, à la vitesse
  d'entrée et à la durée de vie**, et à une sélection plus faible (0,88 à χ = 0,25).
- **Il se perd à deux endroits.** À χ = 4 l'industrie s'effondre : la moitié de la demande
  est perdue et il reste 5,6 firmes. À un taux de distribution de 0,75 les firmes ne
  peuvent pas financer leurs installations : les taux sont de 0,24 et 0,27, et le label
  coût unitaire perd 0,54 de capacité par l'accumulation.
- **Une correction à la lecture du plan.** Le plan dit que l'avantage monte avec χ. C'est
  la moyenne sur la grille (μ = +0,28). Au défaut il culmine entre χ = 0,5 et 1 et retombe
  au-delà.
- **La turbulence vient avec la porte.** À une vitesse d'entrée de 1 l'industrie mixte est
  calme (2 % de la demande perdue, un pic de prix à 1,4 fois le prix de production) et le
  résultat est le même (0,93). Mais E0 échoue alors : sans tirages la capacité s'installe à
  1,3 fois la demande et 1 graine sur 50 passe ; à une vitesse de 2, 26 et 19 graines
  passent.

### L'horizon

- **200 périodes suffisent pour le résultat principal, pas pour les cellules lentes.** Au
  défaut la part gagnée est de 0,92 à 200 périodes et de 0,97 à 400. À λ = 1 elle est de
  0,55 et 0,72.
- **Un verdict « dans la dérive » à 200 périodes peut être une compétition qui n'est pas
  finie** : 41 % des graines au défaut et 69 % des graines à λ = 1 n'ont pas de domination
  à cette date.

## Où en est chaque hypothèse

| # | Hypothèse | Verdict | Preuves | Par rapport à la lecture du plan |
| --- | --- | --- | --- | --- |
| H1 | La règle du coût unitaire gagne là où la firme au coût le plus bas fixe le prix | Vérifiée | E1 : 0,92 au défaut sur 2 000 graines ; E6 : elle envahit et résiste ; un paramètre à la fois : tient autour du défaut | Identique. Ses conditions sont maintenant listées : une règle de baisse, l'autofinancement, un taux de distribution de 0,5 au plus, des procédés qui se diffusent |
| H1′ | La règle du taux de profit ne peut pas perdre systématiquement | Infirmée sous les règles de baisse ; tient sous la sous-enchère universelle | E1 : elle perd 0,92 des graines ; E6 : son envahisseur est éliminé dans 0,96 des graines | Identique |
| H2 | L'avantage croît avec le biais à la Marx | En partie : U inversé | Bloc `bias` : 0,51 ; 0,74 ; 0,88 ; 0,92 ; 0,92 ; 0,91 ; 0,81 ; 0,81 ; 0,77 pour β = 0 à 6 | Précisée. Le biais n'est pas nécessaire : l'ensemble neutre donne 0,66, au-delà de la dérive sur 1 000 graines |
| H3 | Là où la sélection passe par l'accumulation elle peut favoriser la règle du taux de profit | Vérifiée | E4 : sous-enchère universelle, baisse systématique avec accélérateur ; Morris : 15 points ; distribution de 0,75 ; réserve jamais libérée | Élargie : la règle du taux de profit gagne 21 cellules de E4 au seuil de 1 %, la règle du coût unitaire 11 |
| H4 | Plus il y a de firmes qui baissent, plus l'avantage est petit | Vérifiée | E1 : 0,92 ; 0,76 ; 0,23 | Identique |
| H5 | Jugé au prix de production l'avantage se réduit, parce que le taux plancher baisse | Résultat vérifié, plus lent plutôt qu'absent ; mécanisme vérifié aux commandes | 0,92 à 0,55 à 200 périodes, 0,72 à 400 ; taux plancher aux commandes 0,25 à 0,18 | Changée : le plan lisait le mécanisme comme non vérifié, sur le taux plancher moyen |
| H6 | L'adoptant du taux de profit ne réalise pas le taux qu'il maximise | Vérifiée contre son attente ; non vérifiée contre le label coût unitaire | Installations : 0,215 attendu, 0,152 réalisé ; labels : 0,151 contre 0,149 | Changée : le plan ne la lisait qu'entre labels |

## Ce que l'analyse change

| Point | Changement proposé |
| --- | --- |
| H2 dans le rapport | « L'avantage demande des techniques sur lesquelles les règles divergent ; il est le plus grand pour un biais modéré et baisse quand les procédés coûtent plus de capital. » Figure 3 du rapport sur neuf niveaux de β |
| H5 dans le rapport | Donner le taux plancher aux commandes à côté de la moyenne. Dire qu'à λ = 1 la sélection est plus lente, avec la part gagnée à 400 périodes |
| H6 dans le rapport | Énoncer les deux lectures ; la diapositive 9 peut montrer la figure 6 |
| Verdicts sur 200 graines | Donner z à côté de « dans la dérive », ou relancer sur 1 000 graines les cellules à moins de 0,15 des contrôles. Trois verdicts changent : ensemble neutre, procédés privés, λ = 0,75 |
| Plan, section 17 | 17 cellules sur 24 dans la dérive à 0,10, et non 15 ; « l'avantage monte avec χ » est une moyenne sur la grille |
| L'horizon | Ajouter 400 périodes comme test de robustesse de E1 et E3 |
| Registre, si le groupe les garde | Les blocs `lambda`, `drift`, `bias`, `horizon` et `oat` comme cellules du plan ; une colonne pour le taux plancher aux commandes dans la ligne de simulation |
| Ouvert au registre | Procédés privés : au-delà de la dérive, donc une condition sur la taille du résultat, pas sur son existence. La dispersion des taux planchers : non testée, et plus nécessaire pour H5 |

## Limites de cette analyse

- **Les simulations complémentaires ne sont pas dans le plan.** Elles ont été choisies
  après lecture des résultats, ce que le rapport devrait dire là où il les utilise.
- **Leur commit n'est pas enregistré.** Git n'était pas lisible depuis la machine qui les
  a lancées. L'arbre de travail a redonné les simulations enregistrées de E1 sur 24
  simulations, sous Python 3.10 alors que le projet demande 3.12.
- **Les traces portent sur 200 graines par cellule**, et la phase du cycle est lue sur une
  seule mesure : le prix pondéré par les ventes contre le prix de production de la
  technique régulatrice.
- **Une lecture du plan n'a pas été recalculée** : qui affiche le prix le plus bas quand
  ce n'est pas le meneur de coût.
- **Toutes les cellules réutilisent les mêmes graines.** La statistique z traite la
  population mixte et ses contrôles comme des échantillons indépendants, ce qu'ils ne sont
  pas exactement.
- **Les figures 1, 4, 5 et 7 sont celles du groupe**, copiées depuis `outputs/figures/`,
  avec leurs légendes en anglais.

## Fichiers

| Fichier | Contenu |
| --- | --- |
| `docs/results/v4-results-full.md`, `-fr.md`, et leur PDF | Ce rapport, en anglais et en français |
| `docs/results/v4-results-short.md`, `-fr.md`, et leur PDF | Les sections 5 et 6 à la taille du rapport final |
| `docs/results/scripts/complementary.py` | Les blocs complémentaires, par le harnais |
| `docs/results/scripts/trace_orders.py` | Les commandes tracées |
| `docs/results/scripts/tables.py`, `figures.py` | Tous les tableaux et figures des deux rapports |
| `docs/results/tables/` | Les tableaux recalculés, un csv chacun |
| `docs/results/img/` | Les figures, en anglais et en français |
| `outputs/complementary/` | Les tables de simulations des blocs complémentaires et des traces |

Source citée : Shaikh, A. (2016), *Capitalism: Competition, Conflict, Crises*, Oxford
University Press, tableau 7.3 (p. 271) ; dans Zotero, bibliothèque perso, référence BMKVYW2U.
