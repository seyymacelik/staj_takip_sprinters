# SSTP-49: Onaylanan Başvurunun Öğrenci Ekranında Güncellenmesi ve Hotfix Regresyon Testi

import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.basvuru_olusturma import basvuru_olustur, basvurular
from src.basvuru_durum import basvuru_durumlarini_getir, basvuru_durumu_guncelle


class TestBasvuruDurum(unittest.TestCase):
    def setUp(self):
        basvurular.clear()

    def test_onaylanan_basvuru_ogrenci_ekraninda_guncellenir(self):
        kayit = basvuru_olustur("2026002", 2)
        basvuru_durumu_guncelle(kayit["id"], "Onaylandı")
        sonuc = basvuru_durumlarini_getir("2026002")
        self.assertEqual(len(sonuc), 1)
        self.assertEqual(sonuc[0]["durum"], "Onaylandı")

    def test_string_id_ile_onaylanan_basvuru_guncellenir(self):
        kayit = basvuru_olustur("2026002", 2)
        basvuru_durumu_guncelle(f" {kayit['id']} ", " Onaylandı ")
        sonuc = basvuru_durumlarini_getir("2026002")
        self.assertEqual(sonuc[0]["durum"], "Onaylandı")

    def test_kesinlesmis_basvuru_durumu_degistirilemez(self):
        kayit = basvuru_olustur("2026002", 2)
        basvuru_durumu_guncelle(kayit["id"], "Onaylandı")
        with self.assertRaises(ValueError):
            basvuru_durumu_guncelle(kayit["id"], "Beklemede")

    def test_gecersiz_durum_hata_verir(self):
        kayit = basvuru_olustur("2026002", 2)
        with self.assertRaises(ValueError):
            basvuru_durumu_guncelle(kayit["id"], "Bilinmiyor")


if __name__ == "__main__":
    unittest.main()
