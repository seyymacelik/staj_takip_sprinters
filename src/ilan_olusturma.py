# SSTP-21: Staj İlanı Oluşturma Modülü

try:
    from src.ilan_listeleme import aktif_ilanlar
except ImportError:
    from ilan_listeleme import aktif_ilanlar


def ilan_olustur(firma, pozisyon, sehir, calisma_sekli):
    if not firma or not pozisyon or not sehir or not calisma_sekli:
        raise ValueError("Tüm ilan alanları zorunludur.")

    yeni_id = max((ilan["id"] for ilan in aktif_ilanlar), default=0) + 1
    yeni_ilan = {
        "id": yeni_id,
        "firma": firma.strip(),
        "pozisyon": pozisyon.strip(),
        "sehir": sehir.strip(),
        "calisma_sekli": calisma_sekli.strip(),
    }
    aktif_ilanlar.append(yeni_ilan)
    return yeni_ilan
