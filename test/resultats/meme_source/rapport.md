# Comparaison statistique Seshat (A) vs Gemini (B)

Articles appariés : **60**  |  seuil : α = 0.05 (q de BH)

## Score de différence

### **15 / 100** : même contenu (IC95 : 13 à 16)

0 = la branche Gemini garde le contenu de chaque article ; 100 = aucun lien avec l'article d'origine.

| partie | score | IC95 | verdict |
|---|---|---|---|
| global | 15 | 13 à 16 | même contenu |
| thematique | 14 | 13 à 15 | même contenu |
| editorial | 15 | 13 à 17 | même contenu |

Par dimension :

| dimension | score | verdict |
|---|---|---|
| sujets | 11 | même contenu |
| domaines | 9 | même contenu |
| concepts | 13 | même contenu |
| problematique_centrale | 22 | même contenu |
| idees_fondamentales | 7 | même contenu |
| valeurs | 44 | contenu largement conservé |
| principes | 7 | même contenu |
| vision_individu_societe | 9 | même contenu |
| rapport_au_changement | 10 | même contenu |
| approche_connaissance | 8 | même contenu |
| approche_argumentative | 7 | même contenu |
| posture_intellectuelle | 34 | contenu largement conservé |
| objectif_editorial | 10 | même contenu |

Échelle : 0-25 même contenu · 25-50 largement conservé · 50-75 partiellement conservé · 75-100 différent. Calcul : pour chaque article, on vérifie si son analyse Gemini est plus proche de son analyse Seshat que de celles des autres articles (AUC). Une dimension remplie d'un seul côté compte comme différente.

## 1. Similarité appariée (même article)

| dimension | sim. appariée [IC95] | sim. hasard | écart | d | top-1 | q |
|---|---|---|---|---|---|---|
| sujets | 0.782 [0.763; 0.801] | 0.407 | 0.375 | 4.284 | 27% | 0.001 * |
| domaines | 0.826 [0.809; 0.842] | 0.517 | 0.309 | 4.746 | 48% | 0.001 * |
| concepts | 0.712 [0.692; 0.732] | 0.441 | 0.271 | 2.969 | 55% | 0.001 * |
| problematique_centrale | 0.679 [0.648; 0.708] | 0.289 | 0.390 | 4.462 | 48% | 0.001 * |
| idees_fondamentales | 0.798 [0.774; 0.820] | 0.414 | 0.384 | 3.216 | 52% | 0.001 * |
| valeurs | 0.699 [0.678; 0.720] | 0.604 | 0.095 | 1.190 | 28% | 0.001 * |
| principes | 0.799 [0.789; 0.810] | 0.557 | 0.243 | 3.158 | 55% | 0.001 * |
| vision_individu_societe | 0.782 [0.766; 0.796] | 0.538 | 0.243 | 3.309 | 48% | 0.001 * |
| rapport_au_changement | 0.810 [0.795; 0.826] | 0.584 | 0.226 | 3.005 | 48% | 0.001 * |
| approche_connaissance | 0.800 [0.775; 0.826] | 0.533 | 0.268 | 2.356 | 23% | 0.001 * |
| approche_argumentative | 0.819 [0.808; 0.832] | 0.566 | 0.253 | 3.015 | 65% | 0.001 * |
| posture_intellectuelle | 0.730 [0.707; 0.755] | 0.608 | 0.122 | 1.365 | 32% | 0.001 * |
| objectif_editorial | 0.866 [0.850; 0.882] | 0.542 | 0.324 | 4.695 | 35% | 0.001 * |

*Interprétation* : B conserve la signature de l'article au-delà du hasard pour **13/13** dimensions.

## 2. Distributions (distance d'énergie, permutations)

| dimension | distance | p | q |
|---|---|---|---|
| sujets | 0.157 | 0.002 | 0.002 * |
| domaines | 0.142 | 0.002 | 0.002 * |
| concepts | 0.179 | 0.002 | 0.002 * |
| problematique_centrale | 0.309 | 0.002 | 0.002 * |
| idees_fondamentales | 0.118 | 0.002 | 0.002 * |
| valeurs | 0.169 | 0.002 | 0.002 * |
| principes | 0.131 | 0.002 | 0.002 * |
| vision_individu_societe | 0.156 | 0.002 | 0.002 * |
| rapport_au_changement | 0.137 | 0.002 | 0.002 * |
| approche_connaissance | 0.122 | 0.002 | 0.002 * |
| approche_argumentative | 0.122 | 0.002 | 0.002 * |
| posture_intellectuelle | 0.182 | 0.002 | 0.002 * |
| objectif_editorial | 0.114 | 0.002 | 0.002 * |
| GLOBAL (13 concaténées) | 0.378 | 0.002 | 0.002 * |

*Interprétation* : q < α signifie que les mots clés issus de Gemini occupent une région de l'espace sémantique différente de ceux issus de Seshat pour cette dimension. Ce test est très sensible : une simple reformulation systématique (même sens, autres mots) suffit à le rendre significatif. Il faut donc le lire avec la section 1 : appariement significatif + distribution différente = même contenu, formulé autrement ; appariement non significatif + distribution différente = contenu différent.

## 3. Clusters

- k retenu (silhouette) : **5**
- Accord des partitions A / B : ARI = 1.000, NMI = 1.000 (0 = hasard, 1 = identiques)
- Silhouette : A = 0.760, B = 0.779
- Dispersion intra-cluster : A = 0.335, B = 0.331 (Mann-Whitney p = 0.458)
- Clustering commun, source x cluster : χ² = 0.000, p = 1.000, V de Cramér = 0.000

```
source   A_seshat  B_gemini
cluster                    
0              12        12
1              12        12
2              12        12
3              12        12
4              12        12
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
explicite       712       712
implicite       728       728
```
χ² p = 1.000