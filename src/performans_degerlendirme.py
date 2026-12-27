"""SSTP-40: Stajyer performans değerlendirme formu (bellek içi prototip)."""
from src.danisman_takip import ATAMALAR

KRITERLER = ["is_kalitesi", "zamaninda_teslim", "iletisim", "ekip_calismasi"]

DEGERLENDIRMELER = {}


def degerlendir(danisman_id, ogrenci_no, puanlar):
    if ogrenci_no not in ATAMALAR.get(danisman_id, set()):
        raise PermissionError("Bu öğrenci size atanmamış")
    eksik = [k for k in KRITERLER if k not in puanlar]
    if eksik:
        raise ValueError("Zorunlu kriterler eksik: " + ", ".join(eksik))
    for kriter in KRITERLER:
        puan = puanlar[kriter]
        if isinstance(puan, bool) or not isinstance(puan, int) or not 1 <= puan <= 5:
            raise ValueError(kriter + " puanı 1-5 arasında tam sayı olmalı")
    DEGERLENDIRMELER[ogrenci_no] = {k: puanlar[k] for k in KRITERLER}
    return sum(puanlar[k] for k in KRITERLER) / len(KRITERLER)
