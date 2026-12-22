# SSTP-30: Öğrenci Başvuru Durumu Görüntüleme ve Güncelleme Modülü

try:
    from src.basvuru_olusturma import basvurular
except ImportError:
    from basvuru_olusturma import basvurular

GECERLI_DURUMLAR = {"Beklemede", "Onaylandı", "Reddedildi"}


def basvuru_durumlarini_getir(ogrenci_no):
    ogrenci_no = str(ogrenci_no).strip()
    return [b for b in basvurular if b["ogrenci_no"] == ogrenci_no]


def basvuru_durumu_guncelle(basvuru_id, yeni_durum):
    if yeni_durum not in GECERLI_DURUMLAR:
        raise ValueError(f"Geçersiz başvuru durumu: {yeni_durum}")

    for basvuru in basvurular:
        if basvuru["id"] == basvuru_id:
            basvuru["durum"] = yeni_durum
            return basvuru

    raise ValueError(f"ID={basvuru_id} olan başvuru bulunamadı.")
