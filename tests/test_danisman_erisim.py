"""SSTP-55: Danışmanın atanmamış öğrenci bilgisine erişim testi."""
from datetime import date

import pytest

from src import danisman_takip, ogrenci_staj_takip
from src.danisman_takip import danisman_ata, ogrenci_staj_bilgisi, ogrencilerim


@pytest.fixture(autouse=True)
def hazirla():
    ogrenci_staj_takip.STAJLAR.clear()
    danisman_takip.ATAMALAR.clear()
    ogrenci_staj_takip.staj_olustur("1001", date(2026, 7, 1), date(2026, 7, 20))
    ogrenci_staj_takip.staj_olustur("1002", date(2026, 7, 1), date(2026, 7, 20))
    danisman_ata("D1", "1001")


def test_atanmamis_ogrenciye_erisim_engellenir():
    with pytest.raises(PermissionError):
        ogrenci_staj_bilgisi("D1", "1002")


def test_atanmis_ogrenciye_erisim_acik():
    assert ogrenci_staj_bilgisi("D1", "1001")["ogrenci_no"] == "1001"


def test_danisman_yalnizca_kendi_ogrencilerini_listeler():
    assert [o["ogrenci_no"] for o in ogrencilerim("D1")] == ["1001"]
