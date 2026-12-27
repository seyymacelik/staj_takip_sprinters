# SSTP-38: Günlük Staj Görevleri ve Çalışma Durumu Kayıt Modülü

gunluk_gorevler = []
GECERLI_DURUMLAR = {"Devam Ediyor", "Tamamlandı", "Engellendi"}


def gorev_kaydi_ekle(ogrenci_no, tarih, gorev_basligi, calisma_durumu="Devam Ediyor", aciklama=""):
    if not ogrenci_no or not tarih or not gorev_basligi:
        raise ValueError("Öğrenci numarası, tarih ve görev başlığı zorunludur.")
    if calisma_durumu not in GECERLI_DURUMLAR:
        raise ValueError(f"Geçersiz çalışma durumu: {calisma_durumu}")

    yeni_id = max((g["id"] for g in gunluk_gorevler), default=0) + 1
    yeni_gorev = {
        "id": yeni_id,
        "ogrenci_no": str(ogrenci_no).strip(),
        "tarih": str(tarih).strip(),
        "gorev_basligi": gorev_basligi.strip(),
        "calisma_durumu": calisma_durumu,
        "aciklama": aciklama.strip(),
    }
    gunluk_gorevler.append(yeni_gorev)
    return yeni_gorev


def gorev_durumu_guncelle(gorev_id, yeni_durum):
    if yeni_durum not in GECERLI_DURUMLAR:
        raise ValueError(f"Geçersiz çalışma durumu: {yeni_durum}")

    for gorev in gunluk_gorevler:
        if gorev["id"] == gorev_id:
            gorev["calisma_durumu"] = yeni_durum
            return gorev

    raise ValueError(f"ID={gorev_id} olan görev kaydı bulunamadı.")


def ogrenci_gorevlerini_getir(ogrenci_no):
    ogrenci_no = str(ogrenci_no).strip()
    return [g for g in gunluk_gorevler if g["ogrenci_no"] == ogrenci_no]
