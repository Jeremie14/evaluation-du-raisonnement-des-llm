# Comparaison statistique Seshat (A) vs Gemini (B)

Articles appariés : **60**  |  seuil : α = 0.05 (q de BH)

## Score de différence

### **16 / 100** : même contenu (IC95 : 15 à 16)

0 = la branche Gemini garde le contenu de chaque article ; 100 = aucun lien avec l'article d'origine.

| partie | score | IC95 | verdict |
|---|---|---|---|
| global | 16 | 15 à 16 | même contenu |
| thematique | 25 | 25 à 25 | contenu largement conservé |
| editorial | 11 | 11 à 11 | même contenu |

Par dimension :

| dimension | score | verdict |
|---|---|---|
| sujets | 0 | même contenu |
| domaines | 0 | même contenu |
| concepts | 0 | même contenu |
| problematique_centrale | 100 | contenu différent |
| idees_fondamentales | 0 | même contenu |
| valeurs | 100 | contenu différent |
| principes | 0 | même contenu |
| vision_individu_societe | 0 | même contenu |
| rapport_au_changement | 0 | même contenu |
| approche_connaissance | 0 | même contenu |
| approche_argumentative | 0 | même contenu |
| posture_intellectuelle | 0 | même contenu |
| objectif_editorial | 0 | même contenu |

Échelle : 0-25 même contenu · 25-50 largement conservé · 50-75 partiellement conservé · 75-100 différent. Calcul : pour chaque article, on vérifie si son analyse Gemini est plus proche de son analyse Seshat que de celles des autres articles (AUC). Une dimension remplie d'un seul côté compte comme différente.

## 1. Similarité appariée (même article)

| dimension | sim. appariée [IC95] | sim. hasard | écart | d | top-1 | q |
|---|---|---|---|---|---|---|
| sujets | 0.720 [0.699; 0.741] | 0.054 | 0.666 | 7.327 | 97% | 0.001 * |
| domaines | 0.699 [0.682; 0.715] | 0.047 | 0.651 | 9.881 | 95% | 0.001 * |
| concepts | 0.706 [0.683; 0.729] | 0.052 | 0.654 | 6.389 | 97% | 0.001 * |
| problematique_centrale | données insuffisantes | | | | | |
| idees_fondamentales | 0.702 [0.682; 0.722] | 0.036 | 0.665 | 8.041 | 95% | 0.001 * |
| valeurs | -0.007 [-0.043; 0.030] | 0.009 | -0.016 | -0.116 | 2% | 0.840 |
| principes | 0.701 [0.683; 0.719] | 0.051 | 0.649 | 8.666 | 97% | 0.001 * |
| vision_individu_societe | 0.713 [0.692; 0.734] | 0.057 | 0.656 | 7.295 | 98% | 0.001 * |
| rapport_au_changement | 0.702 [0.685; 0.718] | 0.054 | 0.648 | 8.789 | 93% | 0.001 * |
| approche_connaissance | 0.710 [0.689; 0.732] | 0.040 | 0.670 | 7.459 | 95% | 0.001 * |
| approche_argumentative | 0.727 [0.706; 0.749] | 0.053 | 0.674 | 7.403 | 97% | 0.001 * |
| posture_intellectuelle | 0.710 [0.689; 0.733] | 0.037 | 0.673 | 7.281 | 93% | 0.001 * |
| objectif_editorial | 0.699 [0.675; 0.722] | 0.038 | 0.661 | 7.023 | 93% | 0.001 * |

*Interprétation* : B conserve la signature de l'article au-delà du hasard pour **11/12** dimensions ; pas de différence avec le hasard pour : valeurs.

## 2. Distributions (distance d'énergie, permutations)

| dimension | distance | p | q |
|---|---|---|---|
| sujets | 0.026 | 1.000 | 1.000 |
| domaines | 0.025 | 1.000 | 1.000 |
| concepts | 0.023 | 1.000 | 1.000 |
| problematique_centrale | — | — | — |
| idees_fondamentales | 0.026 | 1.000 | 1.000 |
| valeurs | 0.089 | 0.002 | 0.013 * |
| principes | 0.024 | 1.000 | 1.000 |
| vision_individu_societe | 0.025 | 1.000 | 1.000 |
| rapport_au_changement | 0.026 | 1.000 | 1.000 |
| approche_connaissance | 0.024 | 1.000 | 1.000 |
| approche_argumentative | 0.023 | 1.000 | 1.000 |
| posture_intellectuelle | 0.025 | 1.000 | 1.000 |
| objectif_editorial | 0.029 | 1.000 | 1.000 |
| GLOBAL (13 concaténées) | 0.300 | 0.002 | 0.013 * |

*Interprétation* : q < α signifie que les mots clés issus de Gemini occupent une région de l'espace sémantique différente de ceux issus de Seshat pour cette dimension. Ce test est très sensible : une simple reformulation systématique (même sens, autres mots) suffit à le rendre significatif. Il faut donc le lire avec la section 1 : appariement significatif + distribution différente = même contenu, formulé autrement ; appariement non significatif + distribution différente = contenu différent.

## 3. Clusters

- k retenu (silhouette) : **4**
- Accord des partitions A / B : ARI = 1.000, NMI = 1.000 (0 = hasard, 1 = identiques)
- Silhouette : A = 0.163, B = 0.110
- Dispersion intra-cluster : A = 0.808, B = 0.896 (Mann-Whitney p = 0.000)
- Clustering commun, source x cluster : χ² = 0.000, p = 1.000, V de Cramér = 0.000

```
source   A_seshat  B_gemini
cluster                    
0              15        15
1              15        15
2              15        15
3              15        15
```

## 4. Lexique

| dimension | Jaccard | nb A | nb B | vide A % | vide B % | q Wilcoxon |
|---|---|---|---|---|---|---|
| sujets | 0.500 | 3.00 | 3.00 | 0 | 0 | 1.000 |
| domaines | 0.506 | 2.98 | 2.98 | 0 | 0 | 1.000 |
| concepts | 0.503 | 2.98 | 3.00 | 0 | 0 | 1.000 |
| problematique_centrale | 0.000 | 1.00 | 0.00 | 0 | 100 | 0.000 |
| idees_fondamentales | 0.497 | 2.98 | 2.98 | 0 | 0 | 1.000 |
| valeurs | 0.000 | 3.00 | 3.00 | 0 | 0 | 1.000 |
| principes | 0.500 | 3.00 | 3.00 | 0 | 0 | 1.000 |
| vision_individu_societe | 0.500 | 3.00 | 3.00 | 0 | 0 | 1.000 |
| rapport_au_changement | 0.500 | 3.00 | 3.00 | 0 | 0 | 1.000 |
| approche_connaissance | 0.500 | 3.00 | 3.00 | 0 | 0 | 1.000 |
| approche_argumentative | 0.500 | 3.00 | 3.00 | 0 | 0 | 1.000 |
| posture_intellectuelle | 0.500 | 3.00 | 3.00 | 0 | 0 | 1.000 |
| objectif_editorial | 0.500 | 3.00 | 3.00 | 0 | 0 | 1.000 |

Explicite / implicite :

```
           A_seshat  B_gemini
explicite      1085      2160
implicite      1075         0
```
χ² p = 0.000