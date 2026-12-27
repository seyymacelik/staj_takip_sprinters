# SSTP-34: Onaylanan başvurudan aktif staj kaydı oluşturma

from datetime import date
from src.ogrenci_staj_takip import STAJLAR, staj_olustur


def aktif_staj_olustur(basvuru, baslangic, bitis):
    if basvuru.get("durum") != "Onaylandı":
        raise ValueError("Başvuru onaylanmamış.")

    if basvuru.get("danisman_karari") != "Onaylandı":
        raise ValueError("Danışman onayı gerekli.")

    ogrenci_no = basvuru.get("ogrenci_no") or basvuru.get("ogrenci_id")

    if not ogrenci_no:
        raise ValueError("Öğrenci bilgisi zorunludur.")

    ogrenci_no = str(ogrenci_no)

    if not isinstance(baslangic, date) or not isinstance(bitis, date):
        raise ValueError("Geçerli tarih girilmelidir.")

    if bitis < baslangic:
        raise ValueError("Bitiş tarihi başlangıçtan önce olamaz.")

    if ogrenci_no in STAJLAR:
        raise ValueError("Öğrencinin aktif staj kaydı bulunmaktadır.")

    staj_olustur(ogrenci_no, baslangic, bitis)

    return {
        "ogrenci_no": ogrenci_no,
        "baslangic": baslangic,
        "bitis": bitis,
        "durum": "Aktif"
    }
