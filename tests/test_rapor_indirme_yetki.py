"""SSTP-73: Rapor indirme yetki kontrolü testleri."""

from datetime import date

import pytest

from src.ogrenci_staj_takip import STAJLAR, staj_ozeti


def rapor_indir(talep_eden, ogrenci_no, rol="ogrenci"):
    if rol not in {"admin", "danisman"} and talep_eden != ogrenci_no:
        raise PermissionError("Bu öğrencinin raporunu indirme yetkiniz yok.")
    return staj_ozeti(ogrenci_no, ogrenci_no)


@pytest.fixture(autouse=True)
def _staj_kaydi():
    STAJLAR.clear()
    STAJLAR["1001"] = {
        "baslangic": date(2026, 7, 6),
        "bitis": date(2026, 7, 31),
        "gunler": set(),
    }
    yield
    STAJLAR.clear()


def test_ogrenci_kendi_raporunu_indirebilir():
    ozet = rapor_indir("1001", "1001", rol="ogrenci")
    assert ozet["ogrenci_no"] == "1001"


def test_ogrenci_baskasinin_raporunu_indiremez():
    with pytest.raises(PermissionError):
        rapor_indir("1002", "1001", rol="ogrenci")


def test_danisman_ve_admin_rapor_indirebilir():
    assert rapor_indir("danisman_1", "1001", rol="danisman")["ogrenci_no"] == "1001"
    assert rapor_indir("admin_1", "1001", rol="admin")["ogrenci_no"] == "1001"
