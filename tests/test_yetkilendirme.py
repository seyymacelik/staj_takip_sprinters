"""
SSTP-46 - Yetkisiz erişim birim testleri
Staj Takip Platformu
"""

import unittest

from src.roller import Rol
from src.yetkilendirme import (
    yetkisi_var_mi,
    yetki_kontrolu,
    YetkiHatasi
)


class YetkilendirmeTestleri(unittest.TestCase):

    def test_ogrenci_ilan_goruntuleyebilir(self):
        self.assertTrue(
            yetkisi_var_mi(
                Rol.OGRENCI, "ilan_goruntule"
            )
        )

    def test_ogrenci_ilan_olusturamaz(self):
        self.assertFalse(
            yetkisi_var_mi(
                Rol.OGRENCI, "ilan_olustur"
            )
        )

    def test_firma_ilan_olusturabilir(self):
        self.assertTrue(
            yetkisi_var_mi(
                Rol.FIRMA_YETKILISI, "ilan_olustur"
            )
        )

    def test_firma_staj_onaylayamaz(self):
        self.assertFalse(
            yetkisi_var_mi(
                Rol.FIRMA_YETKILISI, "staj_onayla"
            )
        )

    def test_koordinator_staj_onaylayabilir(self):
        self.assertTrue(
            yetki_kontrolu(
                Rol.KOORDINATOR, "staj_onayla"
            )
        )

    def test_yetkisiz_islem_engellenir(self):
        with self.assertRaises(YetkiHatasi):
            yetki_kontrolu(
                Rol.OGRENCI, "staj_onayla"
            )

    def test_gecersiz_rol_reddedilir(self):
        self.assertFalse(
            yetkisi_var_mi(
                "gecersiz_rol", "ilan_goruntule"
            )
        )

    def test_tanimsiz_islem_reddedilir(self):
        self.assertFalse(
            yetkisi_var_mi(
                Rol.KOORDINATOR, "tanimsiz_islem"
            )
        )

    def test_bos_rol_reddedilir(self):
        self.assertFalse(
            yetkisi_var_mi(
                None, "ilan_goruntule"
            )
        )

    def test_danisman_ilan_silemez(self):
        self.assertFalse(
            yetkisi_var_mi(
                Rol.AKADEMIK_DANISMAN,
                "kendi_ilanini_sil"
            )
        )


if __name__ == "__main__":
    unittest.main()
