# SSTP-36: Tamamlanan ve kalan staj günlerinin hesaplanması


def staj_gunu_hesapla(toplam_gun, onayli_gunler):
    if not isinstance(toplam_gun, int) or toplam_gun < 0:
        raise ValueError("Toplam staj günü geçersiz.")

    tamamlanan_gun = len(set(onayli_gunler))
    kalan_gun = max(0, toplam_gun - tamamlanan_gun)

    return {
        "toplam_gun": toplam_gun,
        "tamamlanan_gun": tamamlanan_gun,
        "kalan_gun": kalan_gun
    }
