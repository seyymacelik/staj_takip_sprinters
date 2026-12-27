"""SSTP-37: Akademik danışman öğrenci staj takip ekranı (bellek içi prototip)."""
from src.ogrenci_staj_takip import STAJLAR, ozet_hesapla

ATAMALAR = {}


def danisman_ata(danisman_id, ogrenci_no):
    ATAMALAR.setdefault(danisman_id, set()).add(ogrenci_no)


def ogrencilerim(danisman_id):
    atananlar = sorted(ATAMALAR.get(danisman_id, set()))
    return [ozet_hesapla(no) for no in atananlar if no in STAJLAR]


def ogrenci_staj_bilgisi(danisman_id, ogrenci_no):
    if ogrenci_no not in ATAMALAR.get(danisman_id, set()):
        raise PermissionError("Bu öğrenci size atanmamış")
    return ozet_hesapla(ogrenci_no)
