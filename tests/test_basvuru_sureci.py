# SSTP-31: Başvuru Süreci Testleri

basvurular = []

def basvuru_olustur(ogrenci_id, ilan_id):
    if any(b["ogrenci_id"] == ogrenci_id and b["ilan_id"] == ilan_id for b in basvurular):
        return {"basarili": False, "mesaj": "Mükerrer başvuru yapılamaz."}
    kayit = {"ogrenci_id": ogrenci_id, "ilan_id": ilan_id, "durum": "Beklemede"}
    basvurular.append(kayit)
    return {"basarili": True, "kayit": kayit}

def test_basarili_basvuru():
    basvurular.clear()
    sonuc = basvuru_olustur(ogrenci_id=101, ilan_id=1)
    assert sonuc["basarili"] is True
    assert sonuc["kayit"]["durum"] == "Beklemede"

def test_mukerrer_basvuru_engelleme():
    basvurular.clear()
    basvuru_olustur(ogrenci_id=101, ilan_id=1)
    ikinci = basvuru_olustur(ogrenci_id=101, ilan_id=1)
    assert ikinci["basarili"] is False
