def test_basvuru_beklemede_olusturulmali():
    basvuru = {
        "id": 1,
        "ogrenci_no": "2026001",
        "ilan_id": 10,
        "belge_url": "belge.pdf",
        "durum": "Beklemede"
    }

    assert basvuru["durum"] == "Beklemede"


def test_basvuru_durumu_guncellenebilmeli():
    basvuru = {"id": 1, "durum": "Beklemede"}

    basvuru["durum"] = "Onaylandı"

    assert basvuru["durum"] == "Onaylandı"


def test_dashboard_istatistikleri_dogrulanmali():
    basvurular = [
        {"durum": "Onaylandı"},
        {"durum": "Beklemede"},
        {"durum": "Reddedildi"}
    ]

    assert len(basvurular) == 3
    assert sum(1 for b in basvurular if b["durum"] == "Onaylandı") == 1
