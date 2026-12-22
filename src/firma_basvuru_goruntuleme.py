"""SSTP-28: Firma başvurularını firma kapsamına göre filtreleyen prototip.

Kimliği doğrulanmış kullanıcı ve ilan-firma eşleşmesi örnek veri olarak
dışarıdan sağlanır. Bu modül gerçek bir oturum veya veri tabanı katmanı değildir.
"""


def firma_basvurularini_goruntule(kullanici, basvurular, ilan_firmalari):
    """Yalnızca kullanıcının firmasına ait gönderilmiş başvuruları döndürür."""
    firma_id = kullanici.get("firma_id")
    if kullanici.get("rol") != "firma_yetkilisi" or firma_id is None:
        raise PermissionError("Firma başvurularını görüntüleme yetkiniz yok.")
    return [
        dict(basvuru)
        for basvuru in basvurular
        if basvuru.get("ilan_id") in ilan_firmalari
        and ilan_firmalari[basvuru["ilan_id"]] == firma_id
        and basvuru.get("durum") in {"Beklemede", "Onaylandı", "Reddedildi"}
    ]
