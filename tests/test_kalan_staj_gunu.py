# SSTP-54: Kalan staj günü hesaplama regresyon testleri

import unittest
from datetime import date

from src.ogrenci_staj_takip import (
    STAJLAR,
    staj_olustur,
    gun_kaydet,
    gun_duzenle,
    ozet_hesapla
)


class KalanStajGunuTestleri(unittest.TestCase):

    def setUp(self):
        STAJLAR.clear()

        staj_olustur(
            "1001",
            date(2026, 7, 6),
            date(2026, 7, 31)
        )

    def test_baslangicta_kalan_gun(self):
        sonuc = ozet_hesapla("1001")
        self.assertEqual(sonuc["kalan_gun"], 20)

    def test_bes_gun_sonrasi_kalan_gun(self):
        for gun in range(6, 11):
            gun_kaydet("1001", date(2026, 7, gun))

        sonuc = ozet_hesapla("1001")

        self.assertEqual(sonuc["tamamlanan_gun"], 5)
        self.assertEqual(sonuc["kalan_gun"], 15)

    def test_duzenleme_sonrasi_kalan_gun(self):
        gun_kaydet("1001", date(2026, 7, 6))

        gun_duzenle(
            "1001",
            date(2026, 7, 6),
            date(2026, 7, 7)
        )

        sonuc = ozet_hesapla("1001")

        self.assertEqual(sonuc["tamamlanan_gun"], 1)
        self.assertEqual(sonuc["kalan_gun"], 19)

    def test_mukerrer_gun_engellenir(self):
        gun_kaydet("1001", date(2026, 7, 6))

        with self.assertRaises(ValueError):
            gun_kaydet("1001", date(2026, 7, 6))

        self.assertEqual(
            ozet_hesapla("1001")["kalan_gun"], 19
        )

    def test_hafta_sonu_kayit_engellenir(self):
        with self.assertRaises(ValueError):
            gun_kaydet("1001", date(2026, 7, 11))

    def test_tarih_araligi_disinda_kayit_engellenir(self):
        with self.assertRaises(ValueError):
            gun_kaydet("1001", date(2026, 8, 3))


if __name__ == "__main__":
    unittest.main()
