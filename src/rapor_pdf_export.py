# SSTP-61: Staj Raporu PDF Dışa Aktarım Modülü

from datetime import datetime


def kayitlari_filtrele(kayitlar, durum=None, ogrenci_no=None):
    sonuc = list(kayitlar)
    if durum is not None and str(durum).strip():
        hedef_durum = str(durum).strip().lower()
        sonuc = [k for k in sonuc if str(k.get("durum", "")).strip().lower() == hedef_durum]
    if ogrenci_no is not None and str(ogrenci_no).strip():
        hedef_ogr = str(ogrenci_no).strip()
        sonuc = [k for k in sonuc if str(k.get("ogrenci_no", "")).strip() == hedef_ogr]
    return sonuc


def _pdf_metin_temizle(metin):
    cevirme = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    temiz = str(metin).translate(cevirme)
    return temiz.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def pdf_rapor_olustur(kayitlar, baslik="Staj Takip Raporu", durum=None, ogrenci_no=None):
    if kayitlar is None:
        raise ValueError("Rapor kayıt listesi boş olamaz.")

    filtrelenmis = kayitlari_filtrele(kayitlar, durum=durum, ogrenci_no=ogrenci_no)
    satirlar = [
        f"{baslik} - Olusturma: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"Toplam Kayit: {len(filtrelenmis)}",
        "------------------------------------------------------------",
    ]

    for idx, kayit in enumerate(filtrelenmis, start=1):
        satirlar.append(
            f"{idx}. Ogrenci: {kayit.get('ogrenci_no', '-')} | "
            f"Firma: {kayit.get('firma', '-')} | "
            f"Durum: {kayit.get('durum', '-')} | "
            f"Gun: {kayit.get('gun', 0)}"
        )

    icerik_komutlari = ["BT", "/F1 11 Tf", "40 780 Td", "16 TL"]
    for i, satir in enumerate(satirlar):
        temiz_satir = _pdf_metin_temizle(satir)
        icerik_komutlari.append(f"({temiz_satir}) Tj" if i == 0 else f"T* ({temiz_satir}) Tj")
    icerik_komutlari.append("ET")
    stream = "\n".join(icerik_komutlari).encode("latin-1", errors="replace")

    pdf_parcalar = [
        b"%PDF-1.4\n",
        b"1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n",
        b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n",
        b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >> endobj\n",
        f"4 0 obj << /Length {len(stream)} >> stream\n".encode("ascii") + stream + b"\nendstream endobj\n",
        b"5 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> endobj\n",
        b"trailer << /Root 1 0 R >>\n%%EOF\n",
    ]
    return b"".join(pdf_parcalar)


def pdf_disa_aktar(kayitlar, dosya_yolu, baslik="Staj Takip Raporu", durum=None, ogrenci_no=None):
    if not dosya_yolu or not str(dosya_yolu).strip():
        raise ValueError("Geçerli bir dosya yolu belirtilmelidir.")

    pdf_baytlari = pdf_rapor_olustur(kayitlar, baslik=baslik, durum=durum, ogrenci_no=ogrenci_no)
    with open(dosya_yolu, "wb") as f:
        f.write(pdf_baytlari)
    return dosya_yolu
