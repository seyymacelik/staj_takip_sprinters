# SSTP-31: Başvuru Onay ve Ret Senaryoları Testleri

def basvuru_durumu_guncelle(basvuru, yeni_durum, aciklama=""):
    gecerli_durumlar = ["Onaylandı", "Reddedildi"]
    if yeni_durum not in gecerli_durumlar:
        return {"basarili": False, "mesaj": "Geçersiz durum."}
    basvuru["durum"] = yeni_durum
    basvuru["aciklama"] = aciklama
    return {"basarili": True, "basvuru": basvuru}

def test_basvuru_onaylama():
    basvuru = {"ogrenci_id": 101, "ilan_id": 1, "durum": "Beklemede"}
    sonuc = basvuru_durumu_guncelle(basvuru, "Onaylandı", "Uygun aday.")
    assert sonuc["basarili"] is True
    assert sonuc["basvuru"]["durum"] == "Onaylandı"

def test_basvuru_reddetme():
    basvuru = {"ogrenci_id": 102, "ilan_id": 1, "durum": "Beklemede"}
    sonuc = basvuru_durumu_guncelle(basvuru, "Reddedildi", "Kriterler uyuşmuyor.")
    assert sonuc["basarili"] is True
    assert sonuc["basvuru"]["durum"] == "Reddedildi"

def test_gecersiz_durum_guncelleme():
    basvuru = {"ogrenci_id": 103, "ilan_id": 1, "durum": "Beklemede"}
    sonuc = basvuru_durumu_guncelle(basvuru, "Silindi")
    assert sonuc["basarili"] is False
