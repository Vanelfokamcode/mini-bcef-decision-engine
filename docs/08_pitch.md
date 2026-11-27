# Pitch de 2 minutes

Je me suis posé une question de business analyst : avant d'envoyer un message à un client d'une banque,
comment décide-t-on qu'on en a le droit ?

J'ai monté un projet personnel en une semaine, en commençant par le cadrage et pas par le code.
J'ai écrit le contexte, le périmètre et les acteurs, puis un flux cible, et surtout une trentaine de questions
que je poserais au métier, car les vraies règles ne sont pas dans les données.

Ensuite j'ai exploré un jeu public de campagnes bancaires, 45 211 lignes. Premier constat : il n'a aucun identifiant client.
Dans une banque c'est un problème, parce qu'on ne peut pas compter les contacts dans le temps, ni relier un consentement
à la bonne personne. J'ai donc ajouté des colonnes simulées, consentement par canal et statut KYC, en le disant clairement.

J'ai écrit un data contract de 13 champs, avec pour chacun la règle si la valeur est vide : en cas de doute, on bloque.
Puis 13 scénarios Gherkin avec un code de rejet et un ordre de priorité. Un moteur Python applique ces règles,
avec un test automatique par scénario, tous au vert.

Résultat : sur 45 211 profils, 53 % sont contactables, et le plafond de contacts à lui seul en bloque 26,6 %.
C'est le genre de chiffre qui fait réagir le marketing, et que je voulais pouvoir chiffrer.

Enfin, sur un deuxième jeu bancaire, j'ai comparé trois règles de consentement pour les comptes à deux personnes :
selon la règle, de 434 à 795 comptes sur 869 sont contactables. Ma conclusion : c'est une décision à valider
avec le métier et la conformité, pas un choix technique.

# Questions pièges et pistes de réponse

1. Pourquoi des données simulées ?
   Aucun jeu public ne contient de consentement ni de KYC. Je l'ai annoncé et j'ai séparé le réel du simulé dans le contrat.
2. Qu'est-ce qui est réel dans les résultats ?
   L'âge, le défaut de crédit et le nombre de contacts. Les pertes liées au KYC et au consentement sont illustratives.
3. Votre arbitrage le plus délicat ?
   La limite du plafond, 2 ou 3 contacts : un client à 2 a déjà reçu 2 contacts. C'est la question 27.
4. Qu'est-ce que vous feriez avec un vrai métier ?
   Valider les hypothèses H1 à H3 et les 30 questions, en commençant par le consentement sur les comptes à deux personnes.
5. Quelles sont les limites ?
   Consentements simulés de façon indépendante, plafond sans fenêtre de 30 jours, pas d'identifiant sur le jeu principal.
