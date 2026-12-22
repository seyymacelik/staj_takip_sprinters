"""SSTP-26: Başvuru formu alan doğrulaması."""
from src.basvuru_formu import eksik_alanlar


def gecersiz_alanlar(form):
    hatalar = []
    if not str(form.get("ogrenci_no", "")).isdigit():
        hatalar.append("ogrenci_no yalnızca rakamlardan oluşmalı")
    eposta = str(form.get("eposta", ""))
    if "@" not in eposta or "." not in eposta.split("@")[-1]:
        hatalar.append("eposta geçersiz")
    if not str(form.get("ilan_id", "")).isdigit():
        hatalar.append("ilan_id sayı olmalı")
    return hatalar


def dogrula(form):
    eksik = eksik_alanlar(form)
    if eksik:
        raise ValueError("Zorunlu alanlar eksik: " + ", ".join(eksik))
    hatalar = gecersiz_alanlar(form)
    if hatalar:
        raise ValueError("Geçersiz alanlar: " + "; ".join(hatalar))
    return True
