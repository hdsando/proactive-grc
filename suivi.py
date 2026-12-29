"""Suivi pédagogique des actions à une date d'arrêté. Python 3.9+."""
import argparse
import csv
from datetime import date
from pathlib import Path


def classer(ligne, arrete):
    jours = (date.fromisoformat(ligne["echeance"]) - arrete).days
    etat = ligne["etat"]
    preuve = ligne["preuve"].strip()
    if etat == "validee":
        if not preuve:
            raise ValueError("Validation sans justificatif")
        return "Clôture validée"
    if etat == "declaree_close":
        return "À vérifier" if preuve else "Preuve manquante"
    if etat != "ouverte":
        raise ValueError("État inconnu")
    if jours < 0:
        return "En retard"
    if jours == 0:
        return "Échéance du jour"
    return "Sous sept jours" if jours <= 7 else "À venir"


def rapport(flux, arrete):
    lecteur = csv.DictReader(flux, strict=True)
    if lecteur.fieldnames != ["id", "responsable", "echeance", "etat", "preuve"]:
        raise ValueError("En-tête CSV inattendu")
    vus = set()
    lignes = []
    for ligne in lecteur:
        if None in ligne or None in ligne.values():
            raise ValueError("Nombre de colonnes incorrect")
        cle = ligne["id"].strip()
        if not cle or cle in vus or not ligne["responsable"].strip():
            raise ValueError(f"Ligne {lecteur.line_num} incomplète ou identifiant répété")
        vus.add(cle)
        statut = classer(ligne, arrete)
        retard = max(0, (arrete - date.fromisoformat(ligne["echeance"])).days)
        delai = "—" if ligne["etat"] == "validee" else str(retard)
        lignes.append(f"{cle} | {ligne['responsable']} | {statut} | {delai}")
    return "\n".join(["Action | Responsable | Suivi | Jours de retard", *lignes])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arrete", type=date.fromisoformat, default="2026-12-15")
    parser.add_argument("--fichier", type=Path, default=Path(__file__).with_name("actions.csv"))
    args = parser.parse_args()
    try:
        with args.fichier.open(encoding="utf-8-sig", newline="") as flux:
            print(rapport(flux, args.arrete))
    except (OSError, ValueError, csv.Error) as erreur:
        parser.error(str(erreur))
