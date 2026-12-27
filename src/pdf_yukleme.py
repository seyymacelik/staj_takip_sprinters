"""SSTP-58: PDF yükleme ve doğrulama modülü (bellek içi prototip)."""

MAX_PDF_BOYUT_BAYT = 10 * 1024 * 1024  # 10 MB
YUKLENEN_PDFLER = {}


class GecersizDosyaTipiError(ValueError):
    """Yüklenen dosya geçerli bir PDF değilse fırlatılır."""


class DosyaBoyutuAsildiError(ValueError):
    """Yüklenen dosya izin verilen maksimum boyutu aşarsa fırlatılır."""


def pdf_dogrula(dosya_adi, icerik, max_boyut=MAX_PDF_BOYUT_BAYT):
    if not isinstance(dosya_adi, str) or not dosya_adi.lower().endswith(".pdf"):
        raise GecersizDosyaTipiError("Yalnızca .pdf uzantılı dosyalar kabul edilir.")

    if not isinstance(icerik, (bytes, bytearray)):
        raise GecersizDosyaTipiError("Dosya içeriği bayt dizisi olmalıdır.")

    veri = bytes(icerik)
    if len(veri) == 0:
        raise GecersizDosyaTipiError("Boş PDF dosyası yüklenemez.")

    if len(veri) > max_boyut:
        raise DosyaBoyutuAsildiError(
            f"PDF boyutu ({len(veri)} bayt) maksimum sınırı ({max_boyut} bayt) aşıyor."
        )

    if not veri.startswith(b"%PDF-"):
        raise GecersizDosyaTipiError("Dosya geçerli bir PDF başlığı içermiyor.")

    return {
        "dosya_adi": dosya_adi,
        "boyut": len(veri),
        "icerik": veri,
    }


def pdf_yukle(kayit_id, dosya_adi, icerik, max_boyut=MAX_PDF_BOYUT_BAYT):
    dogrulanan = pdf_dogrula(dosya_adi, icerik, max_boyut=max_boyut)
    kayit = {
        "kayit_id": str(kayit_id),
        "dosya_adi": dogrulanan["dosya_adi"],
        "boyut": dogrulanan["boyut"],
        "icerik": dogrulanan["icerik"],
    }
    YUKLENEN_PDFLER[kayit["kayit_id"]] = kayit
    return kayit
