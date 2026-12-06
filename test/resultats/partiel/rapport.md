# Comparaison statistique Seshat (A) vs Gemini (B)

Articles appariés : **60**  |  seuil : α = 0.05 (q de BH)

## Score de différence

### **73 / 100** : contenu partiellement conservé (IC95 : 70 à 73)

0 = la branche Gemini garde le contenu de chaque article ; 100 = aucun lien avec l'article d'origine.

| partie | score | IC95 | verdict |
|---|---|---|---|
| global | 73 | 70 à 73 | contenu partiellement conservé |
| thematique | 13 | 11 à 14 | même contenu |
| editorial | 100 | 95 à 100 | contenu différent |

Par dimension :

| dimension | score | verdict |
|---|---|---|
| sujets | 13 | même contenu |
| domaines | 8 | même contenu |
| concepts | 12 | même contenu |
| problematique_centrale | 18 | même contenu |
| idees_fondamentales | 100 | contenu différent |
| valeurs | 98 | contenu différent |
| principes | 100 | contenu différent |
| vision_individu_societe | 100 | contenu différent |
| rapport_au_changement | 100 | contenu différent |
| approche_connaissance | 100 | contenu différent |
| approche_argumentative | 99 | contenu différent |
| posture_intellectuelle | 100 | contenu différent |
| objectif_editorial | 100 | contenu différent |

Échelle : 0-25 même contenu · 25-50 largement conservé · 50-75 partiellement conservé · 75-100 différent. Calcul : pour chaque article, on vérifie si son analyse Gemini est plus proche de son analyse Seshat que de celles des autres articles (AUC). Une dimension remplie d'un seul côté compte comme différente.

## 1. Similarité appariée (même article)

| dimension | sim. appariée [IC95] | sim. hasard | écart | d | top-1 | q |
|---|---|---|---|---|---|---|
| sujets | 0.788 [0.770; 0.805] | 0.404 | 0.384 | 4.612 | 28% | 0.003 * |
| domaines | 0.835 [0.816; 0.855] | 0.500 | 0.335 | 4.317 | 60% | 0.003 * |
| concepts | 0.706 [0.685; 0.725] | 0.448 | 0.258 | 2.967 | 55% | 0.003 * |
| problematique_centrale | 0.679 [0.648; 0.708] | 0.289 | 0.390 | 4.462 | 65% | 0.003 * |
| idees_fondamentales | 0.338 [0.314; 0.361] | 0.339 | -0.001 | -0.027 | 8% | 0.948 |
| valeurs | 0.449 [0.427; 0.469] | 0.444 | 0.004 | 0.087 | 12% | 0.229 |
| principes | 0.475 [0.457; 0.491] | 0.481 | -0.007 | -0.163 | 13% | 0.948 |
| vision_individu_societe | 0.508 [0.488; 0.530] | 0.511 | -0.003 | -0.077 | 10% | 0.948 |
| rapport_au_changement | 0.533 [0.506; 0.560] | 0.539 | -0.006 | -0.091 | 7% | 0.948 |
| approche_connaissance | 0.540 [0.526; 0.554] | 0.545 | -0.005 | -0.104 | 12% | 0.948 |
| approche_argumentative | 0.500 [0.475; 0.525] | 0.496 | 0.004 | 0.058 | 10% | 0.535 |
| posture_intellectuelle | 0.619 [0.601; 0.640] | 0.624 | -0.005 | -0.090 | 2% | 0.948 |
| objectif_editorial | 0.528 [0.505; 0.550] | 0.532 | -0.004 | -0.075 | 7% | 0.948 |

*Interprétation* : B conserve la signature de l'article au-delà du hasard pour **4/13** dimensions ; pas de différence avec le hasard pour : idees_fondamentales, valeurs, principes, vision_individu_societe, rapport_au_changement, approche_connaissance, approche_argumentative, posture_intellectuelle, objectif_editorial.

## 2. Distributions (distance d'énergie, permutations)

| dimension | distance | p | q |
|---|---|---|---|
| sujets | 0.152 | 0.002 | 0.002 * |
| domaines | 0.132 | 0.002 | 0.002 * |
| concepts | 0.177 | 0.002 | 0.002 * |
| problematique_centrale | 0.309 | 0.002 | 0.002 * |
| idees_fondamentales | 0.792 | 0.002 | 0.002 * |
| valeurs | 0.855 | 0.002 | 0.002 * |
| principes | 0.666 | 0.002 | 0.002 * |
| vision_individu_societe | 0.583 | 0.002 | 0.002 * |
| rapport_au_changement | 0.523 | 0.002 | 0.002 * |
| approche_connaissance | 0.508 | 0.002 | 0.002 * |
| approche_argumentative | 0.573 | 0.002 | 0.002 * |
| posture_intellectuelle | 0.380 | 0.002 | 0.002 * |
| objectif_editorial | 0.520 | 0.002 | 0.002 * |
| GLOBAL (13 concaténées) | 1.171 | 0.002 | 0.002 * |

*Interprétation* : q < α signifie que les mots clés issus de Gemini occupent une région de l'espace sémantique différente de ceux issus de Seshat pour cette dimension. Ce test est très sensible : une simple reformulation systématique (même sens, autres mots) suffit à le rendre significatif. Il faut donc le lire avec la section 1 : appariement significatif + distribution différente = même contenu, formulé autrement ; appariement non significatif + distribution différente = contenu différent.

## 3. Clusters

- k retenu (silhouette) : **10**
- Accord des partitions A / B : ARI = 0.432, NMI = 0.720 (0 = hasard, 1 = identiques)
- Silhouette : A = 0.193, B = 0.217
- Dispersion intra-cluster : A = 0.303, B = 0.334 (Mann-Whitney p = 0.000)
- Clustering commun, source x cluster : χ² = 120.000, p = 0.000, V de Cramér = 1.000

```
source   A_seshat  B_gemini
cluster                    
0              12         0
1               0        12
2              12         0
3              12         0
4              12         0
5               0        12
6              12         0
7               0        12
8               0        12
9               0        12
```

## 4. Lexique

| dimension | Jaccard | nb A | nb B | vide A % | vide B % | q Wilcoxon |
|---|---|---|---|---|---|---|
| sujets | 0.000 | 2.00 | 2.00 | 0 | 0 | 1.000 |
| domaines | 0.000 | 2.00 | 2.00 | 0 | 0 | 1.000 |
| concepts | 0.000 | 2.00 | 2.00 | 0 | 0 | 1.000 |
| problematique_centrale | 0.000 | 1.00 | 1.00 | 0 | 0 | 1.000 |
| idees_fondamentales | 0.000 | 2.00 | 2.00 | 0 | 0 | 1.000 |
| valeurs | 0.000 | 2.00 | 2.00 | 0 | 0 | 1.000 |
| principes | 0.000 | 2.00 | 2.00 | 0 | 0 | 1.000 |
| vision_individu_societe | 0.000 | 2.00 | 2.00 | 0 | 0 | 1.000 |
| rapport_au_changement | 0.000 | 2.00 | 2.00 | 0 | 0 | 1.000 |
| approche_connaissance | 0.000 | 2.00 | 2.00 | 0 | 0 | 1.000 |
| approche_argumentative | 0.000 | 2.00 | 2.00 | 0 | 0 | 1.000 |
| posture_intellectuelle | 0.000 | 2.00 | 2.00 | 0 | 0 | 1.000 |
| objectif_editorial | 0.000 | 2.00 | 2.00 | 0 | 0 | 1.000 |

Explicite / implicite :

```
           A_seshat  B_gemini
explicite       678       678
implicite       762       762
```
χ² p = 1.000