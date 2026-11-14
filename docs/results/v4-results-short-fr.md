---
title: "ABM version 4 : résultats et analyse de sensibilité"
subtitle: "Rapport court, à la taille des sections 5 et 6 du rapport final, 10 novembre 2026"
lang: fr
---

**Ce que c'est.** Un brouillon des sections 5 (Résultats, 3 pages) et 6 (Analyse de
sensibilité, 0,75 page) du rapport de 10 pages, à la taille que leur donne son plan dans
`final-model-proposal.md`. Les preuves de chaque phrase sont dans `v4-results-full-fr.md`.

- **Taille.** Dans la mise en page du PDF joint (A4, 11 pt, marges de 2,5 cm) la section 5
  tient en trois pages et la section 6 en 0,75 page, avec leurs cinq figures et leur
  tableau.
- **Illustrations.** Les figures 2, 4, 5 et 6 sont celles du groupe, depuis
  `outputs/figures/`, avec leurs légendes en anglais. La figure 3 est redessinée pour ce
  rapport (`docs/results/scripts/figures.py`) : elle porte les deux résultats qui ont
  changé. Le tableau 3 est réduit aux tests qui comptent.
- **Simulations complémentaires.** Les chiffres sur 2 000, 1 000 ou 500 graines, à 400
  périodes, sur neuf niveaux de β, un paramètre à la fois, et ceux lus aux commandes
  viennent de simulations faites pour cette analyse, hors du plan enregistré. Le rapport
  devrait le dire, ou le groupe les enregistrer.
- **Ce qui a changé par rapport aux lectures du plan.** L'avantage est en U inversé selon
  le biais (H2) ; à λ = 1 la sélection est plus lente, pas absente, et le taux plancher
  baisse aux commandes (H5) ; le label taux de profit manque le taux qu'il attendait, mais
  pas celui de son rival (H6).
- **Vocabulaire.** Label coût unitaire et label taux de profit : les firmes qui suivent la
  règle du coût unitaire (unit-cost rule) et la règle du taux de profit (profit-rate
  rule). Graine : une simulation (seed). Taux plancher : le taux h de la règle du taux de
  profit (hurdle).

\newpage

## 5. Résultats

### 5.1 Le cas nul et le résultat principal

Sans progrès technique l'industrie se comporte comme le veut la concurrence réelle (real
competition) sous la règle de prix par défaut (expérience E0). Dans 50 et 49 graines sur 50
le prix gravite autour du prix de production, qu'il croise 24 fois par simulation ; les
installations neuves gagnent le taux général (0,159 contre 0,16) et 0,3 % de la demande est
perdue. Avec progrès technique l'industrie est turbulente (figure 2) : la capacité oscille
entre 0,3 et 1,5 fois la demande, dont 7 % est perdue.

![Figure 2. Une simulation aux valeurs par défaut, et la même industrie sans progrès technique.](img/fig2_typical_run.png){width=56%}

Dans la population mixte le label coût unitaire gagne 0,92 des graines (intervalle à 95 % de
0,91 à 0,94, 2 000 graines), contre 0,50 et 0,50 dans les deux contrôles, où les deux labels
suivent une même règle. Il gagne 0,22 du marché par le prix et finit à 0,85 de la capacité.
Tout dépend de qui peut baisser les prix : 0,92 quand seul un meneur de coût baisse, 0,76
quand toute firme en sous-utilisation baisse, et 0,23 quand toutes les firmes
sous-enchérissent, car des prix égaux ne déplacent aucune part de marché. H1 et H4 sont
vérifiées. H1′ (la règle du taux de profit ne peut pas perdre systématiquement) est rejetée
sous la baisse des prix.

### 5.2 Le biais du progrès technique

L'avantage demande des techniques sur lesquelles les deux règles divergent. Quand les
procédés économisent du coût opératoire sans coût en capital (β = 0), les deux règles les
gardent tous et l'issue est dans la dérive (0,51). La part gagnée monte à 0,92 pour β entre
1 et 2, puis retombe à 0,77 à β = 6 (figure 3, à gauche) : H2 ne tient que jusqu'à un biais
modéré. Deux canaux donnent cette forme. Le gain par le prix croît avec le biais, de 0,11 à
0,24 du marché. Le gain par l'accumulation culmine à β = 1 puis retombe, parce que le label
coût unitaire garde des procédés qui coûtent toujours plus de capital : à β = 6 son taux
réalisé est 1,7 point sous celui de son rival. Un ensemble d'innovations neutre, sur lequel
les règles divergent pour un tiers des commandes, donne encore 0,66 (0,63–0,68).

![Figure 3. Part des graines gagnées par le label coût unitaire selon le biais β (à gauche) et selon le poids λ du prix de production (au centre) ; taux plancher du label taux de profit (à droite). Règle de prix par défaut ; la bande grise est l'étendue des contrôles.](img/fig3_short_fr.png){width=100%}

### 5.3 Le mécanisme : le prix d'évaluation

Quand la règle du taux de profit juge les techniques au prix de production plutôt qu'au prix
de la firme (λ = 1), l'avantage du label coût unitaire se réduit à 0,55 (0,52–0,58, dans la
dérive) après 200 périodes et à 0,72 après 400 : la sélection ralentit sans s'arrêter
(figure 3, au centre). Le taux plancher moyen de cette règle ne l'explique pas : il monte de
0,170 à 0,183. Le taux plancher au moment des commandes l'explique (figure 3, à droite) :
0,25 à λ = 0, 0,18 à λ = 1. Jugeant à son propre prix, le label taux de profit passe 47 % de
ses commandes quand le prix dépasse le prix de production, à un taux plancher de 0,39. Ses
installations coûtent alors 15 % de plus par unité que la technique la moins chère ; elles
devaient gagner 0,34 et réalisent 0,13. Jugeant au prix de production, il achète à chaque
phase des installations 2 % plus chères en coût unitaire et 13 % moins chères en capital. H5
est vérifiée dans son résultat et, aux commandes, dans son mécanisme.

H6 a deux réponses. Le label taux de profit ne réalise pas le taux qu'il maximise : 0,152
réalisé pour 0,215 attendu. Il réalise pourtant un peu plus que son rival, 0,151 contre
0,149, alors que pour Shaikh le coût le plus bas a le taux soutenable le plus élevé (2016,
tableau 7.3). Le signe s'inverse quand les guerres de prix durcissent.

### 5.4 Conditions et canaux

La figure 4 donne la carte des 48 cellules de E4. La règle de prix compte d'abord, la règle
d'investissement ensuite. La part gagnée moins la moyenne des contrôles vaut en moyenne
+0,22 sous l'avantage de coût (cost-edge cutting), −0,11 sous la baisse systématique et
−0,18 sous la sous-enchère universelle ; +0,06 avec l'autofinancement et −0,11 avec
l'accélérateur. La règle du coût unitaire gagne sous l'avantage de coût avec
l'autofinancement (0,77 à 0,96 dans sept cellules sur huit). Sous l'accélérateur sa part
tombe à 0,60 (0,57–0,64, 1 000 graines). À r̄ = 0,10, 17 cellules sur 24 sont dans la
dérive, mais le progrès technique y est plus lent : la comparaison n'est pas à conditions
égales. La décomposition (figure 5) montre deux canaux : le label coût unitaire gagne par le
prix dans chaque cellule sous l'avantage de coût, et perd par l'accumulation là où il perd.

![Figure 4. Part des graines gagnées par le label coût unitaire dans les 48 cellules de E4.](img/fig4_heatmaps.png){width=88%}

![Figure 5. Variation de la part du label coût unitaire, par canal (cellules biaisées à la Marx, r̄ = 0,16).](img/fig5_decomposition.png){width=88%}

### 5.5 Où la règle du taux de profit gagne

H3 est vérifiée. Le label taux de profit gagne au-delà de la dérive sous la sous-enchère
universelle (son rival prend 0,21 à 0,23 des graines avec l'autofinancement à r̄ = 0,16) et
sous la baisse systématique avec l'accélérateur (0,11 et 0,12), où le label coût unitaire
perd 0,17 à 0,30 de capacité par l'accumulation. Sur E4 le label taux de profit gagne 21
cellules au seuil de 1 %, son rival 11. L'invasion (E6) confirme les deux côtés. Sous
l'avantage de coût, une firme coût unitaire parmi neuf firmes taux de profit triple sa part
(0,33 contre 0,10 en contrôle) ; une firme taux de profit parmi neuf firmes coût unitaire
disparaît dans 96 % des graines. Sous la sous-enchère universelle c'est elle qui grandit, de
0,10 à 0,17.

## 6. Analyse de sensibilité

Un criblage de Morris sur douze paramètres classe ce dont dépend le résultat principal
(figure 6). L'intensité de sélection χ, le taux de distribution et la baisse de prix
dominent (μ* de 0,42, 0,37 et 0,35 sur la part gagnée moins la moyenne des contrôles) ; le
biais β vient sixième. Chaque effet a un σ aussi grand que son μ* : les paramètres
interagissent. Sur la grille le label coût unitaire gagne au-delà de la dérive dans 62
points, le label taux de profit dans 15, tous avec un taux de distribution au-dessus du
défaut, la plupart avec installations durables et biais fort.

![Figure 6. Criblage de Morris (130 points, 100 graines) : μ*, son intervalle à 95 %, et σ.](img/fig6_morris.png){width=90%}

Quand un seul paramètre varie (300 graines), le résultat tient pour toute baisse de prix
(0,85 à 0,92), toute vitesse d'entrée (0,92 à 0,93) et une intensité de sélection d'au plus
1. Il tombe dans la dérive à χ = 4, où la moitié de la demande se perd, et à un taux de
distribution de 0,75 (0,53), où les firmes ne peuvent plus investir. Des tests discrets
(tableau 3), deux en fixent la taille, la diffusion des procédés et la réserve
d'amortissement ; six autres le laissent de 0,90 à 0,98.

| Tableau 3. Test, à la règle par défaut | Part gagnée (base 0,92) | E0, graines sur 50 |
| --- | --- | --- |
| Sans heures supplémentaires | 0,77 | 26 et 27 |
| Entrant au prix le plus bas | 0,93 | 0 et 0 |
| Procédés privés (1 000 graines) | 0,63 | – |
| Réserve toujours ou jamais libérée | 0,80 ; (0,39) | 0 et 0 ; 50 et 33 |
| Taux général de 0,10 ; 400 périodes | 0,80 ; 0,97 | 50 et 50 ; – |
