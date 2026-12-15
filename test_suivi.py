import io
import unittest
from datetime import date
from pathlib import Path
from suivi import rapport

BASE = Path(__file__).resolve().parent
DATE = date(2026, 12, 15)
ENTETE = "id,responsable,echeance,etat,preuve\n"


class Suivi(unittest.TestCase):
    def test_exemple(self):
        with (BASE / "actions.csv").open(encoding="utf-8") as flux:
            self.assertEqual(rapport(flux, DATE) + "\n",
                             (BASE / "attendu.txt").read_text(encoding="utf-8"))

    def test_arrete_mobile(self):
        ligne = ENTETE + "A,Test,2026-12-23,ouverte,\n"
        for jour, libelle in [(15, "À venir"), (16, "Sous sept jours"),
                             (23, "Échéance du jour"), (24, "En retard | 1")]:
            self.assertIn(libelle, rapport(io.StringIO(ligne), date(2026, 12, jour)))

    def test_rejets(self):
        for ligne in ["A,X,2026-12-01,validee, ", "A,X,2026-02-30,ouverte,",
                      "A,X,2026-12-01,fermee,", "A,,2026-12-01,ouverte,",
                      "A,X,2026-12-01,ouverte", "A,X,2026-12-01,ouverte,,X"]:
            with self.subTest(ligne=ligne), self.assertRaises(ValueError):
                rapport(io.StringIO(ENTETE + ligne), DATE)

    def test_doublon(self):
        with self.assertRaises(ValueError):
            rapport(io.StringIO(ENTETE + "A,X,2026-12-01,ouverte,\n" * 2), DATE)


if __name__ == "__main__":
    unittest.main()
