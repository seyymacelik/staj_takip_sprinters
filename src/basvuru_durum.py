# SSTP-30 & SSTP-49 (Hotfix): Öğrenci Başvuru Durumu Görüntüleme ve Güncelleme Modülü

try:
    from src.basvuru_olusturma import basvurular
except ImportError:
    from basvuru_olusturma import basvurular

GECERLI_DURUMLAR = {"Beklemede", "Onaylandı", "Reddedildi"}
KESINLESMIS_DURUMLAR = {"Onaylandı", "Reddedildi"}


def basvuru_durumlarini_getir(ogrenci_no):
    ogrenci_no = str(ogrenci_no).strip()
    return [b for b in basvurular if str(b["ogrenci_no"]).strip() == ogrenci_no]


def basvuru_durumu_guncelle(basvuru_id, yeni_durum):
    if yeni_durum is None:
        raise ValueError("Başvuru durumu boş olamaz.")

    yeni_durum = str(yeni_durum).strip()
    if yeni_durum not in GECERLI_DURUMLAR:
        raise ValueError(f"Geçersiz başvuru durumu: {yeni_durum}")

    try:
        hedef_id = int(str(basvuru_id).strip())
    except (TypeError, ValueError):
        raise ValueError(f"Geçersiz başvuru ID: {basvuru_id}")

    for basvuru in basvurular:
        if basvuru["id"] == hedef_id:
            if basvuru["durum"] in KESINLESMIS_DURUMLAR:
                raise ValueError("Kesinleşmiş başvurunun durumu tekrar değiştirilemez.")
            basvuru["durum"] = yeni_durum
            return basvuru

    raise ValueError(f"ID={hedef_id} olan başvuru bulunamadı.")
