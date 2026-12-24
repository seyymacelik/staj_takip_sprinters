"""SSTP-7: Akademik danışmanın başvuru değerlendirme prototipi.

Modelleme varsayımı: Danışman, firma tarafından onaylanan başvuruyu ikinci
aşamada değerlendirir; firma kararı ayrı alanda korunur.
"""


def danisman_basvurularini_goruntule(kullanici, basvurular, ogrenci_danismanlari):
    """Atanmış öğrencilerin firma onaylı kayıtlarını listeler."""
    danisman_id = kullanici.get("id")
    if kullanici.get("rol") != "akademik_danisman" or danisman_id is None:
        raise PermissionError("Danışman değerlendirme yetkiniz yok.")
    return [
        dict(basvuru)
        for basvuru in basvurular
        if basvuru.get("ogrenci_id") in ogrenci_danismanlari
        and ogrenci_danismanlari[basvuru["ogrenci_id"]] == danisman_id
        and basvuru.get("firma_karari") == "Onaylandı"
    ]


def danisman_karari_ver(kullanici, basvuru, ogrenci_danismanlari, karar, gerekce=""):
    """Atanmış öğrenci için geçerli kararı, gerekçeyi ve sonucu döndürür."""
    if not danisman_basvurularini_goruntule(kullanici, [basvuru], ogrenci_danismanlari):
        raise PermissionError("Bu başvuruyu değerlendirme yetkiniz yok.")
    if basvuru.get("danisman_karari") is not None:
        raise ValueError("Başvuru daha önce değerlendirilmiş.")
    if karar not in {"Onaylandı", "Reddedildi"}:
        raise ValueError("Geçersiz karar.")
    gerekce = gerekce.strip() if isinstance(gerekce, str) else ""
    if karar == "Reddedildi" and not gerekce:
        raise ValueError("Ret gerekçesi zorunludur.")
    return {**basvuru, "danisman_karari": karar, "durum": karar,
            "ret_gerekcesi": gerekce if karar == "Reddedildi" else ""}
