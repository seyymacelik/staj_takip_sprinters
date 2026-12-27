
# SSTP-72: Rapor Teslim Hatirlatma Zamanlayicisi

from datetime import date, timedelta
from .teslim_bildirim import bildirim_olustur


def hatirlatmalari_gonder(raporlar, bugun=None):
    if bugun is None:
        bugun = date.today()

    gonderilenler = []

    for rapor in raporlar:
        if rapor["teslim_edildi"]:
            continue

        son_tarih = date.fromisoformat(
            rapor["son_teslim_tarihi"]
        )

        hatirlatma_tarihi = son_tarih - timedelta(days=3)

        if bugun != hatirlatma_tarihi:
            continue

        bildirim = bildirim_olustur(
            rapor["ogrenci_no"],
            rapor["rapor_id"],
            "teslim_hatirlatma",
            "Staj raporunuzun teslim tarihine 3 gun kaldi."
        )

        if bildirim is not None:
            gonderilenler.append(bildirim)

    return gonderilenler
