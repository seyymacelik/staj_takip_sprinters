# SSTP-21: Staj İlanı Düzenleme Modülü

try:
    from src.ilan_listeleme import aktif_ilanlar
except ImportError:
    from ilan_listeleme import aktif_ilanlar


def ilan_duzenle(ilan_id, firma=None, pozisyon=None, sehir=None, calisma_sekli=None):
    for ilan in aktif_ilanlar:
        if ilan["id"] == ilan_id:
            if firma is not None:
                ilan["firma"] = firma.strip()
            if pozisyon is not None:
                ilan["pozisyon"] = pozisyon.strip()
            if sehir is not None:
                ilan["sehir"] = sehir.strip()
            if calisma_sekli is not None:
                ilan["calisma_sekli"] = calisma_sekli.strip()
            return ilan

    raise ValueError(f"ID={ilan_id} olan staj ilanı bulunamadı.")
