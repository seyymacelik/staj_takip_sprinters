# SSTP-48: Aynı Staj İlanına Mükerrer Başvuru Kontrolü Testi

import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.basvuru_olusturma import basvuru_olustur, basvurular


class TestMukerrerBasvuru(unittest.TestCase):
    def setUp(self):
        basvurular.clear()

    def test_ilk_basvuru_basarili(self):
        kayit = basvuru_olustur("2026001", 1)
        self.assertEqual(kayit["durum"], "Beklemede")
        self.assertEqual(len(basvurular), 1)

    def test_ayni_ilana_mukerrer_basvuru_engellenir(self):
        basvuru_olustur("2026001", 1)
        with self.assertRaises(ValueError):
            basvuru_olustur("2026001", 1)
        self.assertEqual(len(basvurular), 1)


if __name__ == "__main__":
    unittest.main()
