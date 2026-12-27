# SSTP-35: Günlük Staj Katılım Kaydı ve Mükerrer Gün Kontrolü Modülü

from datetime import datetime

katilim_kayitlari = []


def katilim_kaydi_ekle(ogrenci_no, tarih, aciklama=""):
    if not ogrenci_no or not tarih:
        raise ValueError("Öğrenci numarası ve tarih alanları zorunludur.")

    ogrenci_no = str(ogrenci_no).strip()
    tarih = str(tarih).strip()

    try:
        datetime.strptime(tarih, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Tarih YYYY-AA-GG formatında olmalıdır.")

    for kayit in katilim_kayitlari:
        if kayit["ogrenci_no"] == ogrenci_no and kayit["tarih"] == tarih:
            raise ValueError("Bu tarih için zaten katılım kaydı bulunmaktadır.")

    yeni_id = max((k["id"] for k in katilim_kayitlari), default=0) + 1
    yeni_kayit = {
        "id": yeni_id,
        "ogrenci_no": ogrenci_no,
        "tarih": tarih,
        "aciklama": aciklama.strip(),
    }
    katilim_kayitlari.append(yeni_kayit)
    return yeni_kayit


def ogrenci_katilimlarini_getir(ogrenci_no):
    ogrenci_no = str(ogrenci_no).strip()
    return [k for k in katilim_kayitlari if k["ogrenci_no"] == ogrenci_no]
