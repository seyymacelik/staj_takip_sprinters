"""SSTP-45: Geçersiz şifre testi."""
import pytest
from src import kullanici_kayit
from src.giris import giris_yap


@pytest.fixture(autouse=True)
def temizle():
    kullanici_kayit.KULLANICILAR.clear()


def test_yanlis_sifre_reddedilir():
    kullanici_kayit.kayit_ol("ogrenci@ornek.com", "dogru1234")
    assert giris_yap("ogrenci@ornek.com", "yanlis123") is False


def test_dogru_sifre_kabul_edilir():
    kullanici_kayit.kayit_ol("ogrenci@ornek.com", "dogru1234")
    assert giris_yap("ogrenci@ornek.com", "dogru1234") is True
