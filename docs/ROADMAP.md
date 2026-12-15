# Suivi des actions | Feuille de route

[Retour à la démonstration](../README.md)

## Périmètre du prototype

Un auditeur prépare sa revue à partir d’un instantané CSV. Le responsable propose une clôture, puis un vérificateur examine la preuve. Le prototype affiche les états saisis. Il ne gère pas les habilitations.

## Prochains contrôles à développer

| Priorité | Fonction | Critère d’acceptation |
|---|---|---|
| 1 | Historique des décisions | Une nouvelle décision conserve la précédente, l’auteur, la date et le motif |
| 2 | Séparation des rôles | Le responsable d’une action ne peut valider sa propre clôture |
| 3 | Reports d’échéance | Un report approuvé laisse visibles l’échéance initiale et la nouvelle date |
| 4 | Revue des justificatifs | Un refus motivé renvoie l’action au responsable et conserve la trace de la pièce examinée |

## Test utilisateur proposé

Demander à un auditeur de retrouver les trois retards, de distinguer A05 de A06 et d’expliquer la ligne A07 sans aide orale. Consigner les difficultés et la version testée avec des données fictives. Aucun retour utilisateur n’est présumé.
