# SSTP-61 & SSTP-71: Staj Raporu PDF Dışa Aktarım ve Veri Bütünlüğü Kontrol Modülü

from datetime import date, datetime

ZORUNLU_ALANLAR = ("ogrenci_no", "ad_soyad", "firma", "durum", "gun")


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
            for alan in ZORUNLU_ALANLAR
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


def _pdf_metin_temizle(metin):
    cevirme = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    temiz = str(metin).translate(cevirme)
    return temiz.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def pdf_rapor_olustur(
    kayitlar,
    baslik="Staj Takip Raporu",
    durum=None,
    ogrenci_no=None,
    baslangic_tarihi=None,
    bitis_tarihi=None,
):
    kayitlari_dogrula(kayitlar)
    filtrelenmis = kayitlari_filtrele(
        kayitlar,
        durum=durum,
        ogrenci_no=ogrenci_no,
        baslangic_tarihi=baslangic_tarihi,
        bitis_tarihi=bitis_tarihi,
    )
    satirlar = [
        f"{baslik} - Olusturma: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"Toplam Kayit: {len(filtrelenmis)}",
        "------------------------------------------------------------",
    ]

    for idx, kayit in enumerate(filtrelenmis, start=1):
        tarih_ek = f" | Tarih: {kayit['tarih']}" if kayit.get("tarih") else ""
        satirlar.append(
            f"{idx}. Ogrenci: {kayit['ogrenci_no']} ({kayit['ad_soyad']}) | "
            f"Firma: {kayit['firma']} | "
            f"Durum: {kayit['durum']} | "
            f"Gun: {kayit['gun']}{tarih_ek}"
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


def pdf_disa_aktar(
    kayitlar,
    dosya_yolu,
    baslik="Staj Takip Raporu",
    durum=None,
    ogrenci_no=None,
    baslangic_tarihi=None,
    bitis_tarihi=None,
):
    if not dosya_yolu or not str(dosya_yolu).strip():
        raise ValueError("Geçerli bir dosya yolu belirtilmelidir.")

    pdf_baytlari = pdf_rapor_olustur(
        kayitlar,
        baslik=baslik,
        durum=durum,
        ogrenci_no=ogrenci_no,
        baslangic_tarihi=baslangic_tarihi,
        bitis_tarihi=bitis_tarihi,
    )
    with open(dosya_yolu, "wb") as f:
        f.write(pdf_baytlari)
    return dosya_yolu
