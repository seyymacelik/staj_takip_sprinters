# SSTP-47: İlan Tarihi Doğrulama Testleri
from datetime import datetime, timedelta

def ilan_tarihi_gecerli_mi(baslangic_tarihi, bitis_tarihi):
    baslangic = datetime.strptime(baslangic_tarihi, "%Y-%m-%d")
    bitis = datetime.strptime(bitis_tarihi, "%Y-%m-%d")
    return bitis > baslangic

def test_gecerli_ilan_tarihi():
    bugun = datetime.now().strftime("%Y-%m-%d")
    gelecek = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d")
    assert ilan_tarihi_gecerli_mi(bugun, gelecek) is True

def test_gecersiz_ilan_tarihi():
    bugun = datetime.now().strftime("%Y-%m-%d")
    gecmis = (datetime.now() - timedelta(days=5)).strftime("%Y-%m-%d")
    assert ilan_tarihi_gecerli_mi(bugun, gecmis) is False
