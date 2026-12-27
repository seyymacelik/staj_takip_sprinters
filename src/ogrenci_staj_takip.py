"""SSTP-52: Öğrenci staj takip ekranı (bellek içi prototip)."""

STAJLAR = {}


def staj_olustur(ogrenci_no, baslangic, bitis):
    if bitis < baslangic:
        raise ValueError("Bitiş tarihi başlangıçtan önce olamaz")
    STAJLAR[ogrenci_no] = {"baslangic": baslangic, "bitis": bitis, "gunler": set()}


def gun_kaydet(ogrenci_no, gun):
    staj = STAJLAR[ogrenci_no]
    if not staj["baslangic"] <= gun <= staj["bitis"]:
        raise ValueError("Gün staj tarih aralığının dışında")
    staj["gunler"].add(gun)


def ozet_hesapla(ogrenci_no):
    staj = STAJLAR[ogrenci_no]
    toplam = (staj["bitis"] - staj["baslangic"]).days + 1
    tamamlanan = len(staj["gunler"])
    return {
        "ogrenci_no": ogrenci_no,
        "baslangic": staj["baslangic"],
        "bitis": staj["bitis"],
        "tamamlanan_gun": tamamlanan,
        "kalan_gun": toplam - tamamlanan,
        "gunluk_kayitlar": sorted(staj["gunler"]),
    }
def gun_duzenle(kayit, yeni_gun):
    """Öğrenci staj kaydındaki gün değerini günceller."""
    if yeni_gun < 0:
        raise ValueError("Gün değeri negatif olamaz.")
    kayit["gun"] = yeni_gun
    return kayit

def staj_ozeti(talep_eden, ogrenci_no):
    if talep_eden != ogrenci_no:
        raise PermissionError("Yalnızca kendi kayıtlarınıza erişebilirsiniz")
    return ozet_hesapla(ogrenci_no)
