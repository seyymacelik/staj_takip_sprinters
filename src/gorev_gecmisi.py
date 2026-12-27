# SSTP-39: Görev Geçmişi Ekranı Modülü

gorev_kayitlari = [
    {"id": 1, "ogrenci_id": 101, "tarih": "2026-11-02", "baslik": "Ortam Kurulumu", "aciklama": "Proje deposu ve geliştirme ortamı kuruldu.", "durum": "Onaylandı"},
    {"id": 2, "ogrenci_id": 101, "tarih": "2026-11-03", "baslik": "Veritabanı Şeması", "aciklama": "Staj tabloları ve ilişkileri oluşturuldu.", "durum": "Beklemede"},
]

def gorev_gecmisi_getir(ogrenci_id, durum=None):
    kayitlar = [g for g in gorev_kayitlari if g["ogrenci_id"] == ogrenci_id]
    if durum:
        kayitlar = [g for g in kayitlar if g["durum"] == durum]
    return sorted(kayitlar, key=lambda x: x["tarih"], reverse=True)

def gorev_gecmisi_ozet(ogrenci_id):
    kayitlar = gorev_gecmisi_getir(ogrenci_id)
    if not kayitlar:
        return "Henüz kayıtlı görev bulunmamaktadır."
    satirlar = [f"[{g['tarih']}] {g['baslik']} - {g['durum']}" for g in kayitlar]
    return "\n".join(satirlar)
