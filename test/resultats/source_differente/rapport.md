# Comparaison statistique Seshat (A) vs Gemini (B)

Articles appariés : **60**  |  seuil : α = 0.05 (q de BH)

## Score de différence

### **99 / 100** : contenu différent (IC95 : 94 à 99)

0 = la branche Gemini garde le contenu de chaque article ; 100 = aucun lien avec l'article d'origine.

| partie | score | IC95 | verdict |
|---|---|---|---|
| global | 99 | 94 à 99 | contenu différent |
| thematique | 100 | 100 à 100 | contenu différent |
| editorial | 98 | 91 à 99 | contenu différent |

Par dimension :

| dimension | score | verdict |
|---|---|---|
| sujets | 100 | contenu différent |
| domaines | 100 | contenu différent |
| concepts | 100 | contenu différent |
| problematique_centrale | 100 | contenu différent |
| idees_fondamentales | 98 | contenu différent |
| valeurs | 100 | contenu différent |
| principes | 99 | contenu différent |
| vision_individu_societe | 100 | contenu différent |
| rapport_au_changement | 100 | contenu différent |
| approche_connaissance | 99 | contenu différent |
| approche_argumentative | 96 | contenu différent |
| posture_intellectuelle | 95 | contenu différent |
| objectif_editorial | 99 | contenu différent |

Échelle : 0-25 même contenu · 25-50 largement conservé · 50-75 partiellement conservé · 75-100 différent. Calcul : pour chaque article, on vérifie si son analyse Gemini est plus proche de son analyse Seshat que de celles des autres articles (AUC). Une dimension remplie d'un seul côté compte comme différente.

## 1. Similarité appariée (même article)

| dimension | sim. appariée [IC95] | sim. hasard | écart | d | top-1 | q |
|---|---|---|---|---|---|---|
| sujets | 0.333 [0.308; 0.358] | 0.418 | -0.085 | -0.911 | 0% | 1.000 |
| domaines | 0.443 [0.425; 0.463] | 0.511 | -0.068 | -0.927 | 0% | 1.000 |
| concepts | 0.382 [0.367; 0.397] | 0.445 | -0.063 | -0.969 | 0% | 1.000 |
| problematique_centrale | 0.190 [0.169; 0.210] | 0.293 | -0.103 | -1.057 | 0% | 1.000 |
| idees_fondamentales | 0.334 [0.310; 0.358] | 0.332 | 0.002 | 0.046 | 7% | 0.596 |
| valeurs | 0.438 [0.414; 0.462] | 0.435 | 0.003 | 0.061 | 15% | 0.516 |
| principes | 0.491 [0.475; 0.508] | 0.489 | 0.003 | 0.066 | 12% | 0.516 |
| vision_individu_societe | 0.511 [0.488; 0.534] | 0.508 | 0.004 | 0.101 | 5% | 0.516 |
| rapport_au_changement | 0.551 [0.528; 0.572] | 0.557 | -0.006 | -0.084 | 10% | 1.000 |
| approche_connaissance | 0.532 [0.519; 0.546] | 0.533 | -0.001 | -0.026 | 5% | 1.000 |
| approche_argumentative | 0.495 [0.471; 0.518] | 0.490 | 0.005 | 0.071 | 8% | 0.516 |
| posture_intellectuelle | 0.639 [0.621; 0.657] | 0.633 | 0.006 | 0.112 | 10% | 0.516 |
| objectif_editorial | 0.551 [0.529; 0.572] | 0.547 | 0.004 | 0.070 | 10% | 0.516 |

*Interprétation* : B conserve la signature de l'article au-delà du hasard pour **0/13** dimensions ; pas de différence avec le hasard pour : sujets, domaines, concepts, problematique_centrale, idees_fondamentales, valeurs, principes, vision_individu_societe, rapport_au_changement, approche_connaissance, approche_argumentative, posture_intellectuelle, objectif_editorial.

## 2. Distributions (distance d'énergie, permutations)

| dimension | distance | p | q |
|---|---|---|---|
| sujets | 0.185 | 0.002 | 0.002 * |
| domaines | 0.163 | 0.002 | 0.002 * |
| concepts | 0.214 | 0.002 | 0.002 * |
| problematique_centrale | 0.355 | 0.002 | 0.002 * |
| idees_fondamentales | 0.820 | 0.002 | 0.002 * |
| valeurs | 0.889 | 0.002 | 0.002 * |
| principes | 0.656 | 0.002 | 0.002 * |
| vision_individu_societe | 0.552 | 0.002 | 0.002 * |
| rapport_au_changement | 0.509 | 0.002 | 0.002 * |
| approche_connaissance | 0.507 | 0.002 | 0.002 * |
| approche_argumentative | 0.599 | 0.002 | 0.002 * |
| posture_intellectuelle | 0.371 | 0.002 | 0.002 * |
| objectif_editorial | 0.521 | 0.002 | 0.002 * |
| GLOBAL (13 concaténées) | 1.216 | 0.002 | 0.002 * |

*Interprétation* : q < α signifie que les mots clés issus de Gemini occupent une région de l'espace sémantique différente de ceux issus de Seshat pour cette dimension. Ce test est très sensible : une simple reformulation systématique (même sens, autres mots) suffit à le rendre significatif. Il faut donc le lire avec la section 1 : appariement significatif + distribution différente = même contenu, formulé autrement ; appariement non significatif + distribution différente = contenu différent.

## 3. Clusters

- k retenu (silhouette) : **10**
- Accord des partitions A / B : ARI = 0.023, NMI = 0.363 (0 = hasard, 1 = identiques)
- Silhouette : A = 0.162, B = 0.199
- Dispersion intra-cluster : A = 0.309, B = 0.332 (Mann-Whitney p = 0.000)
- Clustering commun, source x cluster : χ² = 120.000, p = 0.000, V de Cramér = 1.000

```
source   A_seshat  B_gemini
cluster                    
0              12         0
1               0        11
2               0        21
3              12         0
4              12         0
5              12         0
6              12         0
7               0         8
8               0        10
9               0        10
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
explicite       686      1440
implicite       754         0
```
χ² p = 0.000