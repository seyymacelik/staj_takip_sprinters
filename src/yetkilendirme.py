"""
SSTP-20 - Rol tabanlı yetkilendirme kontrolü
Staj Takip Platformu
"""

from .roller import Rol
from .izinler import ROL_IZINLERI


class YetkiHatasi(PermissionError):
    """Yetkisiz işlem hatası."""


def yetkisi_var_mi(rol, islem):
    """Kullanıcının ilgili işlem için rol iznini kontrol eder."""

    if not isinstance(rol, (Rol, str)):
        return False

    if not isinstance(islem, str):
        return False

    try:
        kullanici_rolu = Rol(rol)
    except ValueError:
        return False

    izinler = ROL_IZINLERI.get(
        kullanici_rolu, frozenset()
    )

    return islem in izinler


def yetki_kontrolu(rol, islem):
    """İşlem yetkisi yoksa erişimi engeller."""

    if not yetkisi_var_mi(rol, islem):
        raise YetkiHatasi(
            "Bu işlemi gerçekleştirme yetkiniz bulunmuyor."
        )

    return True
