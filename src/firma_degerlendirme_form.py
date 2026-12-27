"""SSTP-59 / SSTP-69: firma değerlendirme formu doğrulaması."""


def firma_degerlendirme_formu(
    kullanici_rolu, firma_id, ogrenci_no, performans,
    devam_durumu, is_disiplini, aciklama
):
    if kullanici_rolu != "firma":
        raise PermissionError("Yalnızca firma yetkilisi değerlendirme yapabilir.")

    alanlar = {
        "firma_id": firma_id,
        "ogrenci_no": ogrenci_no,
        "performans": performans,
        "devam_durumu": devam_durumu,
        "is_disiplini": is_disiplini,
        "aciklama": aciklama,
    }
    eksik = [
        alan for alan, deger in alanlar.items()
        if deger is None or not str(deger).strip()
    ]
    if eksik:
        raise ValueError("Zorunlu alanlar eksik: " + ", ".join(eksik))

    for alan in ("performans", "devam_durumu", "is_disiplini"):
        puan = alanlar[alan]
        if isinstance(puan, bool) or not isinstance(puan, int) or not 1 <= puan <= 5:
            raise ValueError(f"{alan} puanı 1-5 arasında tam sayı olmalıdır.")

    return {
        "firma_id": str(firma_id).strip(),
        "ogrenci_no": str(ogrenci_no).strip(),
        "performans": performans,
        "devam_durumu": devam_durumu,
        "is_disiplini": is_disiplini,
        "aciklama": str(aciklama).strip(),
        "ortalama_puan": round((performans + devam_durumu + is_disiplini) / 3, 2),
    }
