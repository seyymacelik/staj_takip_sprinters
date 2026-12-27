# SSTP-56: Görev Güncelleme Regresyon Testleri
from src.gorev_gecmisi import gorev_kayitlari, gorev_gecmisi_getir

def gorev_guncelle(gorev_id, yeni_baslik=None, yeni_aciklama=None, yeni_durum=None):
    for gorev in gorev_kayitlari:
        if gorev["id"] == gorev_id:
            if yeni_baslik:
                gorev["baslik"] = yeni_baslik
            if yeni_aciklama:
                gorev["aciklama"] = yeni_aciklama
            if yeni_durum:
                gorev["durum"] = yeni_durum
            return {"basarili": True, "gorev": gorev}
    return {"basarili": False, "mesaj": "Görev bulunamadı."}

def test_gorev_baslik_guncelleme_diger_alanlari_bozmamali():
    sonuc = gorev_guncelle(2, yeni_baslik="Güncel Veritabanı Şeması")
    assert sonuc["basarili"] is True
    assert sonuc["gorev"]["baslik"] == "Güncel Veritabanı Şeması"
    assert sonuc["gorev"]["durum"] == "Beklemede"
    assert sonuc["gorev"]["tarih"] == "2026-11-03"

def test_olmayan_gorev_guncelleme():
    sonuc = gorev_guncelle(999, yeni_baslik="Geçersiz Güncelleme")
    assert sonuc["basarili"] is False
