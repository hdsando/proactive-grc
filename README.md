# Proactive GRC | Suivi des actions d’audit

À la date d’arrêté, qui relancer et quelles preuves vérifier ? Cette démonstration locale classe sept actions fictives. Un responsable qui déclare une action terminée doit encore fournir un justificatif et obtenir sa validation.

[Jeu fictif](actions.csv) · [Rapport attendu](attendu.txt) · [Feuille de route](docs/ROADMAP.md)

## Essayer en deux minutes

Télécharger les fichiers du dépôt dans un même dossier. Ouvrir un terminal dans ce dossier et lancer les commandes suivantes avec Python 3.9 ou supérieur. Sous Windows, remplacer au besoin `python3` par `py -3`. Aucun paquet à installer.

```sh
python3 suivi.py
python3 test_suivi.py
python3 suivi.py --arrete 2026-12-23
```

Le premier rapport utilise la date fixe du 15 décembre 2026. Les tests comparent sa sortie à un résultat écrit à l’avance. La dernière commande montre comment A03 passe de « Sous sept jours » à un jour de retard si les états restent identiques.

## Lire le rapport

| Action | Décision au 15 décembre |
|---|---|
| A01 | Relancer la comptabilité pour les 14 jours de retard |
| A02 à A04 | Traiter l’échéance du jour, anticiper les sept prochains jours, puis suivre les échéances ultérieures |
| A05 | Demander le justificatif manquant, même si l’agence a déclaré la clôture |
| A06 | Examiner la pièce P06 avant de valider |
| A07 | Conserver la référence P07 avec la décision de validation |

Trois actions non validées sont en retard (A01, A05 et A06). La colonne de retard reste visible même quand une preuve est attendue. Pour A07, le tiret signifie que le retard historique ne peut pas être calculé sans date de validation.

## Reproduire un cas

Copier actions.csv sous un autre nom et utiliser `python3 suivi.py --fichier essai.csv`. Conserver l’en-tête et l’encodage UTF-8. Utiliser exclusivement des cas inventés.

- Chaque action a un identifiant unique, un responsable et une échéance au format AAAA-MM-JJ.
- Les états admis sont `ouverte`, `declaree_close` et `validee`. Le dernier exige une référence de preuve.
- Les jours sont calendaires. Le délai de sept jours est un choix illustratif configurable dans le code, sans portée réglementaire.

Le script lit un instantané. Il ne vérifie ni la pièce elle-même, ni l’identité du valideur, ni l’historique des changements. Aucun fichier n’est transmis en réseau. Pour proposer un test, [ouvrir une issue](https://github.com/hdsando/proactive-grc/issues) avec la version Python, une ligne fictive, la date et les résultats attendu et observé.

## English

Run `python3 suivi.py` to review seven synthetic audit actions. An owner’s closure declaration stays pending until evidence is reviewed. Run `python3 test_suivi.py` to check the reference report, due-date boundaries and invalid input. This local prototype does not store approvals or verify evidence.
