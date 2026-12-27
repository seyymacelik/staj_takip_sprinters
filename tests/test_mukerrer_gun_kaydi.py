# SSTP-53: Aynı Staj Günü İçin Mükerrer Katılım Kaydı Testi

import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.gunluk_katilim import (
    katilim_kaydi_ekle,
    katilim_kayitlari,
    ogrenci_katilimlarini_getir,
)


class TestMukerrerGunKaydi(unittest.TestCase):
    def setUp(self):
        katilim_kayitlari.clear()

    def test_gunluk_katilim_basarili_kaydedilir(self):
        kayit = katilim_kaydi_ekle("2026001", "2026-11-03", "Veritabanı analizi yapıldı.")
        self.assertEqual(kayit["tarih"], "2026-11-03")
        self.assertEqual(len(ogrenci_katilimlarini_getir("2026001")), 1)

    def test_ayni_gun_mukerrer_katilim_engellenir(self):
        katilim_kaydi_ekle("2026001", "2026-11-03")
        with self.assertRaises(ValueError):
            katilim_kaydi_ekle("2026001", "2026-11-03")
        self.assertEqual(len(katilim_kayitlari), 1)

    def test_farkli_ogrenci_ayni_gun_kayit_ekleyebilir(self):
        katilim_kaydi_ekle("2026001", "2026-11-03")
        katilim_kaydi_ekle("2026002", "2026-11-03")
        self.assertEqual(len(katilim_kayitlari), 2)


if __name__ == "__main__":
    unittest.main()
