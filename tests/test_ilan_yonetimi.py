# SSTP-23: İlan Yönetimi Birim Testleri
from src.ilan_listeleme import ilanlari_listele, ilanlari_filtrele, ilani_sil

def test_ilan_listeleme():
    ilanlar = ilanlari_listele()
    assert isinstance(ilanlar, list)
    assert len(ilanlar) >= 1

def test_ilan_filtreleme_sehir():
    sonuc = ilanlari_filtrele(sehir="Düzce")
    assert all(ilan["sehir"] == "Düzce" for ilan in sonuc)

def test_ilan_silme():
    onceki_uzunluk = len(ilanlari_listele())
    silindi_mi = ilani_sil(999)  # Olmayan id testi
    assert silindi_mi is False
    assert len(ilanlari_listele()) == onceki_uzunluk
