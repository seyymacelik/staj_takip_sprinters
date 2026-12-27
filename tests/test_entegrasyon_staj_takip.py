# SSTP-42: Staj Takip Süreci Entegrasyon Testleri
from src.gorev_gecmisi import gorev_kayitlari, gorev_gecmisi_getir, gorev_gecmisi_ozet

def test_gorev_ekleme_ve_gecmis_entegrasyonu():
    yeni_gorev = {
        "id": 3,
        "ogrenci_id": 101,
        "tarih": "2026-11-04",
        "baslik": "API Entegrasyonu",
        "aciklama": "Staj takip servisleri bağlandı.",
        "durum": "Beklemede",
    }
    gorev_kayitlari.append(yeni_gorev)

    kayitlar = gorev_gecmisi_getir(101)
    assert len(kayitlar) >= 3
    assert kayitlar[0]["baslik"] == "API Entegrasyonu"

def test_durum_filtreleme_ve_ozet_entegrasyonu():
    bekleyenler = gorev_gecmisi_getir(101, durum="Beklemede")
    assert len(bekleyenler) >= 1
    assert all(g["durum"] == "Beklemede" for g in bekleyenler)

    ozet = gorev_gecmisi_ozet(101)
    assert "API Entegrasyonu" in ozet
    assert "Beklemede" in ozet
