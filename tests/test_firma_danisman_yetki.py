"""SSTP-7/28/29 prototiplerinin birim testleri (sentetik veriler)."""
import unittest
from src.firma_basvuru_goruntuleme import firma_basvurularini_goruntule
from src.firma_basvuru_karari import firma_karari_ver
from src.danisman_basvuru_karari import (
    danisman_basvurularini_goruntule, danisman_karari_ver
)


class BasvuruYetkiTestleri(unittest.TestCase):
    def setUp(self):
        self.firma = {"rol": "firma_yetkilisi", "firma_id": 1}
        self.danisman = {"rol": "akademik_danisman", "id": 9}
        self.ilanlar = {10: 1, 20: 2}
        self.atananlar = {101: 9, 102: 8}
        self.basvuru = {"ogrenci_id": 101, "ilan_id": 10, "durum": "Beklemede"}

    def test_firma_yalniz_kendi_ilanlarini_gorur(self):
        yabanci = {**self.basvuru, "ilan_id": 20}
        taslak = {**self.basvuru, "durum": "Taslak"}
        self.assertEqual(firma_basvurularini_goruntule(
            self.firma, [self.basvuru, yabanci, taslak], self.ilanlar),
            [self.basvuru])

    def test_yetkisiz_rol_goruntuleyemez(self):
        with self.assertRaises(PermissionError):
            firma_basvurularini_goruntule({"rol": "ogrenci", "firma_id": 1},
                                          [self.basvuru], self.ilanlar)

    def test_firma_onayi(self):
        sonuc = firma_karari_ver(self.firma, self.basvuru, self.ilanlar, "Onaylandı")
        self.assertEqual(sonuc["durum"], "Onaylandı")
        self.assertEqual(self.basvuru["durum"], "Beklemede")

    def test_yabanci_firma_karari_engellenir(self):
        with self.assertRaises(PermissionError):
            firma_karari_ver({"rol": "firma_yetkilisi", "firma_id": 2},
                             self.basvuru, self.ilanlar, "Onaylandı")

    def test_firma_gerekcesiz_ret_engellenir(self):
        with self.assertRaises(ValueError):
            firma_karari_ver(self.firma, self.basvuru, self.ilanlar, "Reddedildi", "  ")

    def test_firma_ikinci_karar_engellenir(self):
        onay = firma_karari_ver(self.firma, self.basvuru, self.ilanlar, "Onaylandı")
        with self.assertRaises(ValueError):
            firma_karari_ver(self.firma, onay, self.ilanlar, "Reddedildi", "Gerekçe")

    def test_danisman_sadece_atananlari_gorur(self):
        onay = firma_karari_ver(self.firma, self.basvuru, self.ilanlar, "Onaylandı")
        yabanci = {**onay, "ogrenci_id": 102}
        self.assertEqual(danisman_basvurularini_goruntule(
            self.danisman, [onay, yabanci], self.atananlar), [onay])

    def test_danisman_ret_gerekcesi_kaydedilir(self):
        onay = firma_karari_ver(self.firma, self.basvuru, self.ilanlar, "Onaylandı")
        sonuc = danisman_karari_ver(self.danisman, onay, self.atananlar,
                                    "Reddedildi", "Staj alanı uygun değil")
        self.assertEqual(sonuc["durum"], "Reddedildi")
        self.assertEqual(sonuc["firma_karari"], "Onaylandı")
        self.assertEqual(sonuc["ret_gerekcesi"], "Staj alanı uygun değil")

    def test_danisman_gerekcesiz_ret_engellenir(self):
        onay = firma_karari_ver(self.firma, self.basvuru, self.ilanlar, "Onaylandı")
        with self.assertRaises(ValueError):
            danisman_karari_ver(self.danisman, onay, self.atananlar, "Reddedildi")

    def test_danisman_yetkisiz_karar_engellenir(self):
        onay = firma_karari_ver(self.firma, self.basvuru, self.ilanlar, "Onaylandı")
        with self.assertRaises(PermissionError):
            danisman_karari_ver(self.danisman, {**onay, "ogrenci_id": 102},
                                 self.atananlar, "Onaylandı")


if __name__ == "__main__":
    unittest.main()
