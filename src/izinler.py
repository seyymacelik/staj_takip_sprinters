"""
SSTP-19 - Rol ve izin matrisi
Staj Takip Platformu
"""

from .roller import Rol


ROL_IZINLERI = {
    Rol.OGRENCI: frozenset({
        "ilan_goruntule",
        "staj_basvurusu_yap",
        "kendi_basvurusunu_goruntule",
        "kendi_stajini_goruntule",
        "rapor_yukle"
    }),

    Rol.AKADEMIK_DANISMAN: frozenset({
        "atanan_ogrencileri_goruntule",
        "atanan_stajlari_takip_et",
        "atanan_raporlari_goruntule"
    }),

    Rol.FIRMA_YETKILISI: frozenset({
        "ilan_olustur",
        "kendi_ilanini_duzenle",
        "kendi_ilanini_sil",
        "kendi_firma_basvurularini_goruntule",
        "kendi_firma_basvurusunu_degerlendir",
        "yetkili_ogrenciyi_degerlendir"
    }),

    Rol.KOORDINATOR: frozenset({
        "stajlari_goruntule",
        "staj_onayla",
        "danisman_ata",
        "raporlari_goruntule",
        "istatistik_goruntule"
    })
}
