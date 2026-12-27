# SSTP-27: Öğrenci Staj Başvurusu Oluşturma Modülü

basvurular = []


def basvuru_olustur(ogrenci_no, ilan_id, belge_url=None):
    if not ogrenci_no or not ilan_id:
        raise ValueError("Öğrenci numarası ve ilan ID zorunludur.")

    ogrenci_no = str(ogrenci_no).strip()
    if not ogrenci_no:
        raise ValueError("Öğrenci numarası boş olamaz.")

       ilan_anahtar = str(ilan_id).strip()
    for mevcut in basvurular:
        if (
            mevcut["ogrenci_no"] == ogrenci_no
            and str(mevcut["ilan_id"]).strip() == ilan_anahtar
        ):
            raise ValueError("Bu staj ilanına daha önce başvuru yapılmış.")

    yeni_id = max((b["id"] for b in basvurular), default=0) + 1
    yeni_basvuru = {
        "id": yeni_id,
        "ogrenci_no": ogrenci_no,
        "ilan_id": ilan_id,
        "belge_url": belge_url,
        "durum": "Beklemede",
    }
    basvurular.append(yeni_basvuru)
    return yeni_basvuru
