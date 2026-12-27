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


def test_maksimum_boyut_asan_pdf_reddedilir():
    buyuk_icerik = b"%PDF-1.4\n" + (b"x" * (MAX_PDF_BOYUT_BAYT + 1))
    with pytest.raises(DosyaBoyutuAsildiError):
        pdf_yukle("staj-2", "buyuk.pdf", buyuk_icerik)
    assert "staj-2" not in YUKLENEN_PDFLER
