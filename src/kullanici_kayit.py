"""SSTP-18: Kullanıcı kayıt modülü (bellek içi prototip)."""
import hashlib

KULLANICILAR = {}


def sifre_ozeti(sifre):
    # Prototip: gerçek sistemde tuzlu hash (bcrypt vb.) kullanılmalı
    return hashlib.sha256(sifre.encode("utf-8")).hexdigest()


def kayit_ol(eposta, sifre):
    if not eposta or "@" not in eposta:
        raise ValueError("Geçersiz e-posta")
    if eposta in KULLANICILAR:
        raise ValueError("E-posta zaten kayıtlı")
    if len(sifre) < 8:
        raise ValueError("Şifre en az 8 karakter olmalı")
    KULLANICILAR[eposta] = sifre_ozeti(sifre)
