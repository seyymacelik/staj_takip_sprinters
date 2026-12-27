"""SSTP-52: Öğrenci staj takip ekranı (bellek içi prototip)."""

from datetime import timedelta

STAJLAR = {}


def _is_gunleri_sayisi(baslangic, bitis):
    if bitis < baslangic:
        return 0
    gun_sayisi = 0
    mevcut = baslangic
    while mevcut <= bitis:
        if mevcut.weekday() < 5:
            gun_sayisi += 1
        mevcut += timedelta(days=1)
    return gun_sayisi


def _gun_dogrula(staj, gun):
    if not staj["baslangic"] <= gun <= staj["bitis"]:
        raise ValueError("Gün staj tarih aralığının dışında")
    if gun.weekday() >= 5:
        raise ValueError("Hafta sonu gün kaydı yapılamaz")


def staj_olustur(ogrenci_no, baslangic, bitis):
    if bitis < baslangic:
        raise ValueError("Bitiş tarihi başlangıçtan önce olamaz")
    STAJLAR[ogrenci_no] = {"baslangic": baslangic, "bitis": bitis, "gunler": set()}


def gun_kaydet(ogrenci_no, gun):
    staj = STAJLAR[ogrenci_no]
    _gun_dogrula(staj, gun)
    if gun in staj["gunler"]:
        raise ValueError("Bu gün zaten kaydedilmiş")
    staj["gunler"].add(gun)


def gun_duzenle(ogrenci_no, eski_gun, yeni_gun):
    """Öğrenci staj kaydındaki gün değerini günceller."""
    staj = STAJLAR[ogrenci_no]
    if eski_gun not in staj["gunler"]:
        raise ValueError("Düzenlenecek gün kaydı bulunamadı")
    _gun_dogrula(staj, yeni_gun)
    if yeni_gun != eski_gun and yeni_gun in staj["gunler"]:
        raise ValueError("Yeni gün zaten kaydedilmiş")
    staj["gunler"].remove(eski_gun)
    staj["gunler"].add(yeni_gun)
    return sorted(staj["gunler"])


def ozet_hesapla(ogrenci_no):
    staj = STAJLAR[ogrenci_no]
    toplam = _is_gunleri_sayisi(staj["baslangic"], staj["bitis"])
    tamamlanan = len(staj["gunler"])
    return {
        "ogrenci_no": ogrenci_no,
        "baslangic": staj["baslangic"],
        "bitis": staj["bitis"],
        "tamamlanan_gun": tamamlanan,
        "kalan_gun": toplam - tamamlanan,
        "gunluk_kayitlar": sorted(staj["gunler"]),
    }


def staj_ozeti(talep_eden, ogrenci_no):
    if talep_eden != ogrenci_no:
        raise PermissionError("Yalnızca kendi kayıtlarınıza erişebilirsiniz")
    return ozet_hesapla(ogrenci_no)
