
from src.basvuru_olusturma import basvurular


def basvuru_istatistikleri(basvuru_listesi=None):
    """
    Başvuru kayıtlarının durumlarına göre istatistiklerini hesaplar.
    """

    if basvuru_listesi is None:
        basvuru_listesi = basvurular

    toplam = len(basvuru_listesi)

    onaylanan = sum(
        1 for basvuru in basvuru_listesi
        if basvuru.get("durum") == "Onaylandı"
    )

    reddedilen = sum(
        1 for basvuru in basvuru_listesi
        if basvuru.get("durum") == "Reddedildi"
    )

    bekleyen = sum(
        1 for basvuru in basvuru_listesi
        if basvuru.get("durum") == "Beklemede"
    )

    return {
        "toplam_basvuru": toplam,
        "onaylanan_basvuru": onaylanan,
        "reddedilen_basvuru": reddedilen,
        "bekleyen_basvuru": bekleyen
    }


def staj_istatistikleri(staj_listesi):
    """
    Staj kayıtlarının durumlarına göre istatistiklerini hesaplar.
    """

    toplam = len(staj_listesi)

    aktif = sum(
        1 for staj in staj_listesi
        if staj.get("durum") == "Aktif"
    )

    tamamlanan = sum(
        1 for staj in staj_listesi
        if staj.get("durum") == "Tamamlandı"
    )

    return {
        "toplam_staj": toplam,
        "aktif_stajyer": aktif,
        "tamamlanan_staj": tamamlanan
    }

def basvurulari_filtrele(basvuru_listesi, durum="Tümü"):
    """Başvuruları seçilen duruma göre filtreler."""

    if durum == "Tümü":
        return basvuru_listesi

    return [
        basvuru for basvuru in basvuru_listesi
        if basvuru.get("durum") == durum
    ]


def stajlari_filtrele(staj_listesi, durum="Tümü"):
    """Stajları seçilen duruma göre filtreler."""

    if durum == "Tümü":
        return staj_listesi

    return [
        staj for staj in staj_listesi
        if staj.get("durum") == durum
    ]
