# Rapport de qualité des données : Bank Marketing (bank-full.csv)

## Vue d'ensemble
- 45 211 lignes, 17 colonnes, séparateur point-virgule
- 0 doublon exact
- 11,7 % de souscriptions (jeu déséquilibré)

## Valeurs manquantes (codées "unknown")
| Colonne | Nombre | Part | Commentaire |
|---|---|---|---|
| job | 288 | 0,6 % | Négligeable |
| education | 1 857 | 4,1 % | Léger |
| contact | 13 020 | 28,8 % | Canal inconnu pour presque 3 clients sur 10 |
| poutcome | 36 959 | 81,7 % | Signifie surtout "jamais contacté avant" |

## Points d'attention
1. Aucun identifiant client : impossible de détecter un même client sur plusieurs lignes
2. Écart de 5 lignes entre poutcome inconnu et pdays = -1
3. DuckDB a converti oui/non en booléens pour default, housing, loan et y
4. duration n'est connue qu'après l'appel : inutilisable pour décider avant contact

## Colonnes utilisables pour nos règles
- Canal : contact
- Pression commerciale : campaign, previous
- Risque : default (proxy du contentieux)

## À simuler (absent du jeu)
- Consentement par canal, statut KYC, date du dernier contact

## Résultats de la deuxième exploration
| Contrôle | Résultat | Lecture |
|---|---|---|
| pdays = -1 et previous = 0 | 0 écart | Les deux colonnes disent la même chose |
| pdays = -1 et poutcome inconnu | 5 écarts | Contactés avant, issue non enregistrée |
| Contacts pendant la campagne | min 1, moyenne 2,8, max 63 | Cas extrême : un client relancé 63 fois |
| Clients avec 3 contacts ou plus | 15 162 (33,5 %) | Un tiers bloqué par un plafond de 2 |
| Âge | 18 à 95 ans | Aucun mineur : règle à tester en simulé |
| Soldes négatifs | 3 766 (8,3 %) | Clients à découvert |
| Crédit en défaut | 815 (1,8 %) | Proxy du contentieux |
| Canal : cellular / unknown / telephone | 64,8 % / 28,8 % / 6,4 % | Un tiers du canal est inconnu |

## Pourquoi l'absence d'identifiant client est un problème
- Sans identifiant, on ne peut désigner un client que par ses informations personnelles, ce qu'on veut éviter en banque
- Un identifiant technique opaque permet la pseudonymisation
- Impossible de compter les contacts dans le temps (plafond de 2 contacts sur 30 jours)
- Impossible de relier le consentement au bon client ou de repérer un client en double
- Ce jeu est probablement anonymisé à la publication : dans une vraie banque, la clé existe

## Décisions à prendre
- Que fait-on d'un contact passé dont l'issue est inconnue (5 cas) ?
- Que fait-on d'un canal inconnu (28,8 %) : on exclut, on suppose le canal le plus fréquent, ou on demande au métier ?
