"""SSTP-29: Firma başvurusu için onay/ret iş kuralları prototipi."""

from .firma_basvuru_goruntuleme import firma_basvurularini_goruntule


def firma_karari_ver(kullanici, basvuru, ilan_firmalari, karar, gerekce=""):
    """Yetkili firma bekleyen başvuruyu değerlendirir ve yeni kayıt döndürür."""
    if not firma_basvurularini_goruntule(kullanici, [basvuru], ilan_firmalari):
        raise PermissionError("Bu başvuruya erişim yetkiniz yok.")
    if basvuru.get("durum") != "Beklemede":
        raise ValueError("Yalnızca bekleyen başvurular değerlendirilebilir.")
    if karar not in {"Onaylandı", "Reddedildi"}:
        raise ValueError("Geçersiz karar.")
    gerekce = gerekce.strip() if isinstance(gerekce, str) else ""
    if karar == "Reddedildi" and not gerekce:
        raise ValueError("Ret gerekçesi zorunludur.")
    return {**basvuru, "durum": karar, "firma_karari": karar,
            "ret_gerekcesi": gerekce if karar == "Reddedildi" else ""}
