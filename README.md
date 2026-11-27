# Mini-BCEF : moteur de décision de contact client

Projet personnel d'apprentissage (analyse métier), sans lien avec un employeur ni une banque.
Question de départ : avant d'envoyer un message à un client, a-t-on le droit de le faire, par quel canal, et pourquoi sinon ?

Les règles sont des **hypothèses à valider avec un métier**. Les données sont publiques, complétées par des colonnes simulées (voir plus bas).

## Ce que le projet contient
| Étape | Livrable | Fichier |
|---|---|---|
| Cadrage | Contexte, périmètre, acteurs, hypothèses | docs/01_contexte.md |
| Flux | Flux As-Is (hypothèse) et To-Be | docs/02_flux.md |
| Questions | 30 questions ouvertes pour le métier | docs/03_questions_ouvertes.md |
| Qualité des données | Rapport sur Bank Marketing | docs/04_rapport_qualite.md |
| Data contract | 13 champs, règle de valeur vide par champ | docs/05_data_contract.yaml |
| Règles | 13 scénarios Gherkin, codes de rejet, ordre de priorité | docs/06_regles_gherkin.feature |
| Comptes à deux personnes | Expérience Berka, 3 règles de consentement comparées | docs/07_comptes_joints.md |
| Preuve | Moteur de décision et 13 tests, un par scénario | src/moteur.py, tests/test_regles.py |

## Architecture
```mermaid
flowchart LR
  A[Bank Marketing, données réelles] --> C[Colonnes simulées : consentement, KYC]
  C --> D[Moteur de décision : 5 règles ordonnées]
  D --> E[Table de décisions avec motifs et traces]
  F[Berka, données réelles] --> G[Expérience comptes à deux personnes]
```

## Résultats sur 45 211 profils
| Décision | Clients | Part |
|---|---|---|
| SEND (contact autorisé) | 24 028 | 53,1 % |
| EXCLUDED_CAP (plafond de contacts) | 12 046 | 26,6 % |
| EXCLUDED_OPT_OUT (aucun consentement) | 5 277 | 11,7 % |
| EXCLUDED_KYC | 3 045 | 6,7 % |
| EXCLUDED_RISK | 815 | 1,8 % |

Comptes à deux personnes (Berka, 869 comptes) : 434 contactables si tous doivent consentir, 620 si le titulaire décide, 795 si un seul suffit.

## Réel ou simulé
- **Réel :** âge, crédit en défaut, nombre de contacts (Bank Marketing), structure des comptes (Berka)
- **Simulé :** consentement par canal, statut KYC, identifiant client, date du dernier contact. Les taux sont inventés pour la démonstration.

## Limites
- Les consentements simulés sont tirés de façon indépendante, ce qui exagère probablement les désaccords sur les comptes à deux personnes
- Le plafond de contacts porte sur toute la campagne, pas sur une fenêtre de 30 jours
- Bank Marketing n'a pas d'identifiant client : pas de résolution d'identité sur ce jeu
- Berka n'a qu'un compte par personne et un modèle titulaire plus utilisateur

## Relancer le projet
```
pip install duckdb pandas numpy pytest
```
Placer `bank-full.csv` (UCI Bank Marketing) dans data/ et les fichiers Berka dans data/berka/, puis :
```
python sql\simulate.py
pytest -v
python sql\appliquer.py
```

## Diagramme BPMN
Le flux cible (To-Be) est modélisé en BPMN : [docs/10_to_be.bpmn](docs/10_to_be.bpmn), à ouvrir dans bpmn.io.
Trois couloirs : Client, Moteur de décision, Conseiller en agence. C'est une hypothèse de processus, pas celui d'une banque réelle.
