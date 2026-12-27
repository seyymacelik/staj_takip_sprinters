# SSTP-61 & SSTP-71: PDF ve Excel Rapor Dışa Aktarım ve Veri Bütünlüğü Testleri

import os
import sys
import tempfile
import unittest

KOK_DIZIN = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if KOK_DIZIN not in sys.path:
    sys.path.insert(0, KOK_DIZIN)

from src.rapor_excel_export import excel_disa_aktar, excel_icerik_olustur
from src.rapor_pdf_export import pdf_disa_aktar, pdf_rapor_olustur


class TestRaporDisaAktarim(unittest.TestCase):
    def setUp(self):
        self.ornek_kayitlar = [
            {
                "ogrenci_no": "2026001",
                "ad_soyad": "Ali Yılmaz",
                "firma": "Ermop",
                "durum": "Onaylandı",
                "gun": 20,
                "tarih": "2026-12-10",
            },
            {
                "ogrenci_no": "2026002",
                "ad_soyad": "Ayşe Demir",
                "firma": "Tekno A.Ş.",
                "durum": "Beklemede",
                "gun": 15,
                "tarih": "2026-12-18",
            },
            {
                "ogrenci_no": "2026003",
                "ad_soyad": "Mehmet Kaya",
                "firma": "Anadolu Yazılım",
                "durum": "Onaylandı",
                "gun": 0,
                "tarih": "2026-12-22",
            },
        ]

    def test_pdf_rapor_gecerli_format_uretir(self):
        pdf_bayt = pdf_rapor_olustur(self.ornek_kayitlar)
        self.assertTrue(pdf_bayt.startswith(b"%PDF-1.4"))
        self.assertTrue(pdf_bayt.strip().endswith(b"%%EOF"))
        self.assertIn(b"2026001", pdf_bayt)
        self.assertIn(b"Ali Yilmaz", pdf_bayt)
        self.assertIn(b"Ermop", pdf_bayt)

    def test_pdf_durum_ve_ogrenci_filtresi(self):
        pdf_bayt = pdf_rapor_olustur(self.ornek_kayitlar, durum="Onaylandı")
        self.assertIn(b"Toplam Kayit: 2", pdf_bayt)
        self.assertIn(b"2026001", pdf_bayt)
        self.assertIn(b"2026003", pdf_bayt)
        self.assertNotIn(b"2026002", pdf_bayt)

        ogr_pdf = pdf_rapor_olustur(self.ornek_kayitlar, ogrenci_no="2026002")
        self.assertIn(b"2026002", ogr_pdf)
        self.assertNotIn(b"2026001", ogr_pdf)

    def test_pdf_ve_excel_tarih_ve_durum_filtresi_eslesir(self):
        pdf_bayt = pdf_rapor_olustur(
            self.ornek_kayitlar,
            durum="Onaylandı",
            baslangic_tarihi="2026-12-15",
            bitis_tarihi="2026-12-25",
        )
        excel_metin = excel_icerik_olustur(
            self.ornek_kayitlar,
            durum="Onaylandı",
            baslangic_tarihi="2026-12-15",
            bitis_tarihi="2026-12-25",
        )
        self.assertIn(b"Toplam Kayit: 1", pdf_bayt)
        self.assertIn(b"2026003", pdf_bayt)
        self.assertNotIn(b"2026001", pdf_bayt)

        satirlar = excel_metin.strip().splitlines()
        self.assertEqual(len(satirlar), 2)
        self.assertIn("2026003", satirlar[1])
        self.assertNotIn("2026001", excel_metin)

    def test_pdf_disa_aktar_dosya_olusturur(self):
        with tempfile.TemporaryDirectory() as gecici_dizin:
            dosya = os.path.join(gecici_dizin, "staj_raporu.pdf")
            donen_yol = pdf_disa_aktar(self.ornek_kayitlar, dosya)
            self.assertEqual(donen_yol, dosya)
            self.assertTrue(os.path.exists(dosya))
            with open(dosya, "rb") as f:
                icerik = f.read()
            self.assertTrue(icerik.startswith(b"%PDF-1.4"))

    def test_pdf_gecersiz_girdi_kontrolu(self):
        with self.assertRaises(ValueError):
            pdf_rapor_olustur(None)
        with self.assertRaises(ValueError):
            pdf_disa_aktar(self.ornek_kayitlar, "   ")

    def test_excel_icerik_baslik_ve_satir_kontrolu(self):
        icerik = excel_icerik_olustur(self.ornek_kayitlar)
        satirlar = icerik.strip().splitlines()
        self.assertEqual(satirlar[0], "ogrenci_no;ad_soyad;firma;durum;gun")
        self.assertEqual(len(satirlar), 4)

    def test_excel_durum_filtresi(self):
        icerik = excel_icerik_olustur(self.ornek_kayitlar, durum="Beklemede")
        self.assertIn("2026002", icerik)
        self.assertNotIn("2026001", icerik)

    def test_excel_disa_aktar_utf8_bom_dosya_olusturur(self):
        with tempfile.TemporaryDirectory() as gecici_dizin:
            dosya = os.path.join(gecici_dizin, "staj_raporu.csv")
            donen_yol = excel_disa_aktar(self.ornek_kayitlar, dosya)
            self.assertEqual(donen_yol, dosya)
            self.assertTrue(os.path.exists(dosya))
            with open(dosya, "rb") as f:
                ham = f.read()
            self.assertTrue(ham.startswith(b"\xef\xbb\xbf"))
            with open(dosya, "r", encoding="utf-8-sig") as f:
                metin = f.read()
            self.assertIn("Ali Yılmaz", metin)

    def test_excel_gecersiz_girdi_kontrolu(self):
        with self.assertRaises(ValueError):
            excel_icerik_olustur(None)
        with self.assertRaises(ValueError):
            excel_disa_aktar(self.ornek_kayitlar, "")

    def test_sstp71_eksik_veri_disa_aktarimda_engellenir(self):
        eksik_kayit = [
            {
                "ogrenci_no": "2026004",
                "ad_soyad": "   ",
                "firma": "Ermop",
                "durum": "Onaylandı",
                "gun": 10,
            }
        ]
        with self.assertRaises(ValueError):
            pdf_rapor_olustur(eksik_kayit)
        with self.assertRaises(ValueError):
            excel_icerik_olustur(eksik_kayit)

        eksik_anahtarli = [{"ogrenci_no": "2026005", "ad_soyad": "Can Ak"}]
        with self.assertRaises(ValueError):
            pdf_rapor_olustur(eksik_anahtarli)
        with self.assertRaises(ValueError):
            excel_icerik_olustur(eksik_anahtarli)

    def test_sstp71_tum_alanlar_eksiksiz_disa_aktarilir(self):
        pdf_bayt = pdf_rapor_olustur(self.ornek_kayitlar)
        excel_metin = excel_icerik_olustur(self.ornek_kayitlar)
        for kayit in self.ornek_kayitlar:
            self.assertIn(kayit["ogrenci_no"], excel_metin)
            self.assertIn(kayit["ad_soyad"], excel_metin)
            self.assertIn(kayit["firma"], excel_metin)
            self.assertIn(kayit["durum"], excel_metin)
            self.assertIn(str(kayit["gun"]), excel_metin)
            self.assertIn(kayit["ogrenci_no"].encode("ascii"), pdf_bayt)
            self.assertIn(f"Gun: {kayit['gun']}".encode("ascii"), pdf_bayt)


if __name__ == "__main__":
    unittest.main()
