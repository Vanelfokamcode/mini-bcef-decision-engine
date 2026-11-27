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
