"""
SSTP-19 - Kullanıcı rollerinin tanımlanması
Staj Takip Platformu
"""

from enum import Enum


class Rol(str, Enum):
    OGRENCI = "ogrenci"
    AKADEMIK_DANISMAN = "akademik_danisman"
    FIRMA_YETKILISI = "firma_yetkilisi"
    KOORDINATOR = "koordinator"
