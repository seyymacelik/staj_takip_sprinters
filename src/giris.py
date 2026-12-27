"""SSTP-18: Giriş modülü."""
from src.kullanici_kayit import KULLANICILAR, sifre_ozeti


def giris_yap(eposta, sifre):
    kayitli = KULLANICILAR.get(eposta)
    return kayitli is not None and kayitli == sifre_ozeti(sifre)
