# Flux de contact client

## As-Is (hypothèse à valider)
```mermaid
flowchart LR
  A[Campagne marketing] --> B[Extraction manuelle de l'audience]
  B --> C[Filtres appliqués à la main]
  C --> D[Envoi massif]
  D --> E[Retours consolidés plus tard]
```

## To-Be (cible)
```mermaid
flowchart LR
  A[Événement client] --> B[Identification du client]
  B --> C{Éligible ?}
  C -- Non --> R[Rejet + motif tracé]
  C -- Oui --> D{Consentement sur ce canal ?}
  D -- Non --> R
  D -- Oui --> E{Pression commerciale OK ?}
  E -- Non --> R
  E -- Oui --> F{Produit simple ou complexe ?}
  F -- Simple --> G[Notification digitale]
  F -- Complexe --> H[Lead pour le conseiller]
```
