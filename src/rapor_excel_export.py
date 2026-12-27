# SSTP-61: Staj Raporu Excel (CSV/UTF-8-SIG) Dışa Aktarım Modülü

import csv
import io

SUTUNLAR = ["ogrenci_no", "ad_soyad", "firma", "durum", "gun"]


def kayitlari_filtrele(kayitlar, durum=None, ogrenci_no=None):
    sonuc = list(kayitlar)
    if durum is not None and str(durum).strip():
        hedef_durum = str(durum).strip().lower()
        sonuc = [k for k in sonuc if str(k.get("durum", "")).strip().lower() == hedef_durum]
    if ogrenci_no is not None and str(ogrenci_no).strip():
        hedef_ogr = str(ogrenci_no).strip()
        sonuc = [k for k in sonuc if str(k.get("ogrenci_no", "")).strip() == hedef_ogr]
    return sonuc


def excel_icerik_olustur(kayitlar, durum=None, ogrenci_no=None, ayirici=";"):
    if kayitlar is None:
        raise ValueError("Rapor kayıt listesi boş olamaz.")

    filtrelenmis = kayitlari_filtrele(kayitlar, durum=durum, ogrenci_no=ogrenci_no)
    tampon = io.StringIO()
    yazici = csv.DictWriter(tampon, fieldnames=SUTUNLAR, delimiter=ayirici, lineterminator="\n")
    yazici.writeheader()

    for kayit in filtrelenmis:
        yazici.writerow({sutun: kayit.get(sutun, "") for sutun in SUTUNLAR})

    return tampon.getvalue()


def excel_disa_aktar(kayitlar, dosya_yolu, durum=None, ogrenci_no=None):
    if not dosya_yolu or not str(dosya_yolu).strip():
        raise ValueError("Geçerli bir dosya yolu belirtilmelidir.")

    icerik = excel_icerik_olustur(kayitlar, durum=durum, ogrenci_no=ogrenci_no)
    with open(dosya_yolu, "w", encoding="utf-8-sig", newline="") as f:
        f.write(icerik)
    return dosya_yolu
