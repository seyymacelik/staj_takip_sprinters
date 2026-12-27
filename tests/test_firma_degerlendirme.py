
# SSTP-69: Firma Degerlendirme Dogrulama Testleri

import unittest

from src.firma_degerlendirme_kayit import (
    degerlendirme_kaydet,
    degerlendirmeler
)


class TestFirmaDegerlendirme(unittest.TestCase):

    def setUp(self):
        degerlendirmeler.clear()

        self.veriler = {
            "kullanici_rolu": "firma",
            "firma_id": "F001",
            "ogrenci_no": "2026001",
            "performans": 5,
            "devam_durumu": 4,
            "is_disiplini": 5,
            "aciklama": "Basarili staj sureci.",
            "yetkili_ogrenciler": ["2026001"]
        }

    def tearDown(self):
        degerlendirmeler.clear()

    def test_zorunlu_alanlar(self):
        alanlar = [
            "firma_id",
            "ogrenci_no",
            "performans",
            "devam_durumu",
            "is_disiplini",
            "aciklama"
        ]

        for alan in alanlar:
            for bos_deger in [None, "", "   "]:
                with self.subTest(alan=alan, deger=bos_deger):
                    veriler = self.veriler.copy()
                    veriler[alan] = bos_deger

                    with self.assertRaisesRegex(
                        ValueError, alan
                    ):
                        degerlendirme_kaydet(**veriler)

                    self.assertEqual(len(degerlendirmeler), 0)

    def test_gecersiz_puan(self):
        for puan in [0, 6, -1]:
            with self.subTest(puan=puan):
                veriler = self.veriler.copy()
                veriler["performans"] = puan

                with self.assertRaises(ValueError):
                    degerlendirme_kaydet(**veriler)

                self.assertEqual(len(degerlendirmeler), 0)

    def test_yetkisiz_kullanici(self):
        veriler = self.veriler.copy()
        veriler["kullanici_rolu"] = "ogrenci"

        with self.assertRaises(PermissionError):
            degerlendirme_kaydet(**veriler)

        self.assertEqual(len(degerlendirmeler), 0)

    def test_yetkisiz_ogrenci(self):
        veriler = self.veriler.copy()
        veriler["ogrenci_no"] = "2026002"

        with self.assertRaises(PermissionError):
            degerlendirme_kaydet(**veriler)

        self.assertEqual(len(degerlendirmeler), 0)

    def test_gecerli_degerlendirme(self):
        sonuc = degerlendirme_kaydet(**self.veriler)

        self.assertEqual(sonuc["ortalama_puan"], 4.67)
        self.assertEqual(len(degerlendirmeler), 1)

    def test_mukerrer_degerlendirme(self):
        degerlendirme_kaydet(**self.veriler)

        with self.assertRaises(ValueError):
            degerlendirme_kaydet(**self.veriler)

        self.assertEqual(len(degerlendirmeler), 1)


if __name__ == "__main__":
    unittest.main()
