# SSTP-61 & SSTP-71: Staj Raporu Excel (CSV/UTF-8-SIG) Dışa Aktarım, Yetki ve Veri Bütünlüğü Modülü

import csv
import io
from datetime import date, datetime

SUTUNLAR = ["ogrenci_no", "ad_soyad", "firma", "durum", "gun"]
YETKILI_ROLLER = {"koordinator", "danisman", "akademik_danisman", "admin", "yonetici"}


def _rol_normallestir(rol):
    cevirme = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    return str(rol).strip().translate(cevirme).lower()


def yetki_dogrula(kullanici_rolu, kayitlar=None, kullanici_ogrenci_no=None, istenen_ogrenci_no=None):
    if kullanici_rolu is None or not str(kullanici_rolu).strip():
        raise PermissionError("Dışa aktarım için kullanıcı yetkisi (rol) doğrulanmalıdır.")

    rol = _rol_normallestir(kullanici_rolu)
    if rol in YETKILI_ROLLER:
        return True

    if rol == "ogrenci":
        if kullanici_ogrenci_no is None or not str(kullanici_ogrenci_no).strip():
            raise PermissionError("Öğrenci rolüyle dışa aktarım için öğrenci numarası doğrulanmalıdır.")
        kendi_no = str(kullanici_ogrenci_no).strip()
        if istenen_ogrenci_no is not None and str(istenen_ogrenci_no).strip():
            if str(istenen_ogrenci_no).strip() != kendi_no:
                raise PermissionError("Öğrenci başka bir öğrencinin kayıtlarını dışa aktaramaz.")
        if kayitlar is not None:
            for kayit in kayitlar:
                if str(kayit.get("ogrenci_no", "")).strip() != kendi_no:
                    raise PermissionError("Öğrenci yalnızca kendi staj kayıtlarını dışa aktarabilir.")
        return True

    raise PermissionError(f"'{kullanici_rolu}' rolü rapor dışa aktarım yetkisine sahip değildir.")


def _tarih_cozumle(deger):
    if isinstance(deger, datetime):
        return deger.date()
    if isinstance(deger, date):
        return deger
    return datetime.strptime(str(deger).strip(), "%Y-%m-%d").date()


def kayitlari_dogrula(kayitlar):
    if kayitlar is None or not isinstance(kayitlar, (list, tuple)):
        raise ValueError("Rapor kayıt listesi geçerli bir liste olmalıdır.")

    for idx, kayit in enumerate(kayitlar, start=1):
        if not isinstance(kayit, dict):
            raise ValueError(f"{idx}. kayıt sözlük formatında olmalıdır.")
        eksik_alanlar = [
            alan
            for alan in SUTUNLAR
            if alan not in kayit
            or kayit[alan] is None
            or (isinstance(kayit[alan], str) and not kayit[alan].strip())
        ]
        if eksik_alanlar:
            raise ValueError(
                f"{idx}. kayıtta veri eksikliği tespit edildi (SSTP-71): {', '.join(eksik_alanlar)}"
            )


def kayitlari_filtrele(
    kayitlar,
    durum=None,
    ogrenci_no=None,
    baslangic_tarihi=None,
    bitis_tarihi=None,
):
    sonuc = list(kayitlar)
    if durum is not None and str(durum).strip():
        hedef_durum = str(durum).strip().lower()
        sonuc = [k for k in sonuc if str(k.get("durum", "")).strip().lower() == hedef_durum]
    if ogrenci_no is not None and str(ogrenci_no).strip():
        hedef_ogr = str(ogrenci_no).strip()
        sonuc = [k for k in sonuc if str(k.get("ogrenci_no", "")).strip() == hedef_ogr]
    if baslangic_tarihi is not None and str(baslangic_tarihi).strip():
        baslangic = _tarih_cozumle(baslangic_tarihi)
        sonuc = [
            k for k in sonuc if k.get("tarih") and _tarih_cozumle(k["tarih"]) >= baslangic
        ]
    if bitis_tarihi is not None and str(bitis_tarihi).strip():
        bitis = _tarih_cozumle(bitis_tarihi)
        sonuc = [
            k for k in sonuc if k.get("tarih") and _tarih_cozumle(k["tarih"]) <= bitis
        ]
    return sonuc


def excel_icerik_olustur(
    kayitlar,
    durum=None,
    ogrenci_no=None,
    baslangic_tarihi=None,
    bitis_tarihi=None,
    ayirici=";",
    kullanici_rolu=None,
    kullanici_ogrenci_no=None,
):
    yetki_dogrula(
        kullanici_rolu,
        kullanici_ogrenci_no=kullanici_ogrenci_no,
        istenen_ogrenci_no=ogrenci_no,
    )
    kayitlari_dogrula(kayitlar)
    filtrelenmis = kayitlari_filtrele(
        kayitlar,
        durum=durum,
        ogrenci_no=ogrenci_no,
        baslangic_tarihi=baslangic_tarihi,
        bitis_tarihi=bitis_tarihi,
    )
    yetki_dogrula(
        kullanici_rolu,
        kayitlar=filtrelenmis,
        kullanici_ogrenci_no=kullanici_ogrenci_no,
        istenen_ogrenci_no=ogrenci_no,
    )
    tampon = io.StringIO()
    yazici = csv.DictWriter(tampon, fieldnames=SUTUNLAR, delimiter=ayirici, lineterminator="\n")
    yazici.writeheader()

    for kayit in filtrelenmis:
        yazici.writerow({sutun: kayit[sutun] for sutun in SUTUNLAR})

    return tampon.getvalue()


def excel_disa_aktar(
    kayitlar,
    dosya_yolu,
    durum=None,
    ogrenci_no=None,
    baslangic_tarihi=None,
    bitis_tarihi=None,
    kullanici_rolu=None,
    kullanici_ogrenci_no=None,
):
    yetki_dogrula(
        kullanici_rolu,
        kullanici_ogrenci_no=kullanici_ogrenci_no,
        istenen_ogrenci_no=ogrenci_no,
    )
    if not dosya_yolu or not str(dosya_yolu).strip():
        raise ValueError("Geçerli bir dosya yolu belirtilmelidir.")

    icerik = excel_icerik_olustur(
        kayitlar,
        durum=durum,
        ogrenci_no=ogrenci_no,
        baslangic_tarihi=baslangic_tarihi,
        bitis_tarihi=bitis_tarihi,
        kullanici_rolu=kullanici_rolu,
        kullanici_ogrenci_no=kullanici_ogrenci_no,
    )
    with open(dosya_yolu, "w", encoding="utf-8-sig", newline="") as f:
        f.write(icerik)
    return dosya_yolu
