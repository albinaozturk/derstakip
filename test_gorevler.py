"""DersTakip birim testleri."""

import unittest
from gorevler import Gorev, oncelige_gore_sirala, ozet_goster


class TestGorevler(unittest.TestCase):
    def test_oncelik_siralama(self):
        liste = [
            Gorev("A", "Normal", "2026-12-28", oncelik=2),
            Gorev("B", "Acil", "2026-12-29", oncelik=1),
            Gorev("C", "Tamamlanan", "2026-12-20", oncelik=1, tamamlandi=True),
        ]
        sirali = oncelige_gore_sirala(liste)
        self.assertEqual([g.baslik for g in sirali], ["Acil", "Normal", "Tamamlanan"])

    def test_ozet_goster(self):
        liste = [
            Gorev("A", "Rapor", "2026-12-29", oncelik=1),
            Gorev("B", "Sunum", "2026-12-30", oncelik=2, tamamlandi=True),
        ]
        metin = ozet_goster(liste)
        self.assertIn("Toplam: 2", metin)
        self.assertIn("%50.0", metin)
        self.assertIn("Acil: 1", metin)


if __name__ == "__main__":
    unittest.main()
