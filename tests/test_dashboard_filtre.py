
from src.istatistik_sorgulari import (
    basvurulari_filtrele,
    stajlari_filtrele,
    basvuru_istatistikleri
)


def test_tum_basvurular_listelenmeli():
    basvurular = [
        {"id": 1, "durum": "Beklemede"},
        {"id": 2, "durum": "Onaylandı"},
        {"id": 3, "durum": "Reddedildi"}
    ]

    sonuc = basvurulari_filtrele(basvurular, "Tümü")

    assert len(sonuc) == 3


def test_onaylanan_basvurular_filtrelenmeli():
    basvurular = [
        {"id": 1, "durum": "Beklemede"},
        {"id": 2, "durum": "Onaylandı"},
        {"id": 3, "durum": "Onaylandı"}
    ]

    sonuc = basvurulari_filtrele(basvurular, "Onaylandı")

    assert len(sonuc) == 2


def test_reddedilen_basvurular_filtrelenmeli():
    basvurular = [
        {"id": 1, "durum": "Reddedildi"},
        {"id": 2, "durum": "Onaylandı"}
    ]

    sonuc = basvurulari_filtrele(basvurular, "Reddedildi")

    assert len(sonuc) == 1
    assert sonuc[0]["id"] == 1


def test_aktif_stajlar_filtrelenmeli():
    stajlar = [
        {"id": 1, "durum": "Aktif"},
        {"id": 2, "durum": "Tamamlandı"},
        {"id": 3, "durum": "Aktif"}
    ]

    sonuc = stajlari_filtrele(stajlar, "Aktif")

    assert len(sonuc) == 2


def test_bos_filtre_sonucu_hata_olusturmamali():
    sonuc = basvurulari_filtrele([], "Onaylandı")

    assert sonuc == []


def test_filtrelenmis_basvuru_istatistikleri():
    basvurular = [
        {"id": 1, "durum": "Onaylandı"},
        {"id": 2, "durum": "Onaylandı"},
        {"id": 3, "durum": "Beklemede"}
    ]

    filtrelenmis = basvurulari_filtrele(
        basvurular, "Onaylandı"
    )

    istatistik = basvuru_istatistikleri(filtrelenmis)

    assert istatistik["toplam_basvuru"] == 2
    assert istatistik["onaylanan_basvuru"] == 2
