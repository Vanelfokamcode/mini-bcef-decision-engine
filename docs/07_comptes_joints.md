# Experience Berka : comptes a deux personnes et consentement

## Donnees (Berka, banque tcheque, 1999) : reelles
- 4 500 comptes, 5 369 personnes, 5 369 liens (table disp)
- Liens : 4 500 OWNER (titulaire), 869 DISPONENT (utilisateur)
- 3 631 comptes a une personne, 869 comptes a deux personnes
- Chaque personne n'a qu'un seul compte

## Consentement : simule (70 % d'accord par personne, tirage independant, graine 0.42)
| Situation | Comptes | Part des 869 |
|---|---|---|
| Les deux d'accord | 434 | 49,9 % |
| Les deux refusent | 74 | 8,5 % |
| Desaccord | 361 | 41,5 % |

## Trois regles comparees
| Regle | Comptes contactables | Part |
|---|---|---|
| Tous doivent consentir | 434 | 49,9 % |
| Le titulaire decide | 620 | 71,3 % |
| Un seul suffit | 795 | 91,5 % |

- 186 comptes : titulaire d'accord, utilisateur refuse (separent "tous" et "titulaire")
- 175 comptes : titulaire refuse, utilisateur d'accord (risque de la regle "un seul suffit")

## Limites
- Consentements tires au sort de facon independante : en realite ils seraient correles
- Modele titulaire + utilisateur, pas deux co-titulaires egaux
- Aucune personne n'a plusieurs comptes dans ce jeu
- Berka et Bank Marketing sont deux banques : aucun lien possible entre eux

## Mon choix de regle (a ecrire avec mes mots)
(a completer : quelle regle, pourquoi, qui paie quoi)
