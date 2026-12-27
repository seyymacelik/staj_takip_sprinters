
# SSTP-72: Teslim Hatirlatma Testleri

import unittest
from datetime import date

from src.hatirlatma_zamanlayici import hatirlatmalari_gonder
from src.teslim_bildirim import bildirimler


class TestHatirlatmaZamanlayici(unittest.TestCase):

    def setUp(self):
        bildirimler.clear()

        self.rapor = {
            "rapor_id": "R001",
            "ogrenci_no": "2026001",
            "son_teslim_tarihi": "2026-12-14",
            "teslim_edildi": False
        }

    def tearDown(self):
        bildirimler.clear()

    def test_uc_gun_kala_hatirlatma(self):
        sonuc = hatirlatmalari_gonder(
            [self.rapor], date(2026, 12, 11)
        )

        self.assertEqual(len(sonuc), 1)
        self.assertEqual(
            sonuc[0]["tur"], "teslim_hatirlatma"
        )

    def test_erken_hatirlatma_gonderilmez(self):
        sonuc = hatirlatmalari_gonder(
            [self.rapor], date(2026, 12, 10)
        )

        self.assertEqual(len(sonuc), 0)

    def test_teslim_edilen_rapora_hatirlatma_yok(self):
        self.rapor["teslim_edildi"] = True

        sonuc = hatirlatmalari_gonder(
            [self.rapor], date(2026, 12, 11)
        )

        self.assertEqual(len(sonuc), 0)

    def test_tekrar_hatirlatma_engellenir(self):
        hatirlatmalari_gonder(
            [self.rapor], date(2026, 12, 11)
        )

        sonuc = hatirlatmalari_gonder(
            [self.rapor], date(2026, 12, 11)
        )

        self.assertEqual(len(sonuc), 0)
        self.assertEqual(len(bildirimler), 1)

    def test_teslim_tarihi_gecmis_rapor(self):
        sonuc = hatirlatmalari_gonder(
            [self.rapor], date(2026, 12, 15)
        )

        self.assertEqual(len(sonuc), 0)


if __name__ == "__main__":
    unittest.main()
