"""SSTP-67: PDF dosya tipi ve boyut doğrulama testleri."""

import pytest

from src.pdf_yukleme import (
    DosyaBoyutuAsildiError,
    GecersizDosyaTipiError,
    MAX_PDF_BOYUT_BAYT,
    YUKLENEN_PDFLER,
    pdf_dogrula,
    pdf_yukle,
)


@pytest.fixture(autouse=True)
def _temizle():
    YUKLENEN_PDFLER.clear()
    yield
    YUKLENEN_PDFLER.clear()


def test_gecerli_pdf_yuklenir():
    icerik = b"%PDF-1.4\n1 0 obj\n<<>>\nendobj\n%%EOF"
    kayit = pdf_yukle("staj-1", "rapor.pdf", icerik)

    assert kayit["kayit_id"] == "staj-1"
    assert kayit["dosya_adi"] == "rapor.pdf"
    assert kayit["boyut"] == len(icerik)
    assert kayit["icerik"] == icerik
    assert "staj-1" in YUKLENEN_PDFLER


def test_pdf_olmayan_uzanti_reddedilir():
    with pytest.raises(GecersizDosyaTipiError):
        pdf_dogrula("malware.exe", b"%PDF-1.4\n%%EOF")


def test_bozuk_pdf_basligi_reddedilir():
    with pytest.raises(GecersizDosyaTipiError):
        pdf_dogrula("sahte.pdf", b"PNG\r\n\x1a\n")


def test_bos_dosya_reddedilir():
    with pytest.raises(GecersizDosyaTipiError):
        pdf_dogrula("bos.pdf", b"")


def test_maksimum_boyut_10_mb_olmalidir():
    assert MAX_PDF_BOYUT_BAYT == 10 * 1024 * 1024


@pytest.mark.parametrize("boyut_mb", [5, 8, 10])
def test_izin_verilen_boyutlarda_pdf_yuklenir(boyut_mb):
    boyut = boyut_mb * 1024 * 1024
    baslik = b"%PDF-1.4\n"
    icerik = baslik + b"x" * (boyut - len(baslik))

    kayit = pdf_yukle("staj-2", "rapor.pdf", icerik)

    assert kayit["boyut"] == boyut
    assert "staj-2" in YUKLENEN_PDFLER


def test_maksimum_boyut_asan_pdf_reddedilir():
    boyut = 10 * 1024 * 1024 + 1
    baslik = b"%PDF-1.4\n"
    buyuk_icerik = baslik + b"x" * (boyut - len(baslik))

    with pytest.raises(DosyaBoyutuAsildiError):
        pdf_yukle("staj-3", "buyuk.pdf", buyuk_icerik)

    assert "staj-3" not in YUKLENEN_PDFLER


@pytest.mark.parametrize("icerik", [None, "PDF icerigi", 123])
def test_gecersiz_icerik_tipi_reddedilir(icerik):
    with pytest.raises(GecersizDosyaTipiError):
        pdf_dogrula("rapor.pdf", icerik)


def test_buyuk_harfli_pdf_uzantisi_kabul_edilir():
    kayit = pdf_yukle(
        "staj-4",
        "RAPOR.PDF",
        b"%PDF-1.4\n%%EOF",
    )

    assert kayit["dosya_adi"] == "RAPOR.PDF"


def test_gecersiz_dosya_sisteme_kaydedilmez():
    with pytest.raises(GecersizDosyaTipiError):
        pdf_yukle("staj-5", "rapor.txt", b"gecersiz icerik")

    assert "staj-5" not in YUKLENEN_PDFLER
