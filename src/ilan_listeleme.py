# SSTP-22: Aktif Staj İlanlarını Listeleme Modülü

aktif_ilanlar = [
    {"id": 1, "firma": "Teknopark Yazılım A.Ş.", "pozisyon": "YBS Stajyeri", "sehir": "Düzce", "calisma_sekli": "Hibrit"},
    {"id": 2, "firma": "Anadolu Veri Analitiği", "pozisyon": "İş Analisti Stajyeri", "sehir": "İstanbul", "calisma_sekli": "Uzaktan"},
    {"id": 3, "firma": "Kuzey Bilişim Sistemleri", "pozisyon": "Yazılım Test Stajyeri", "sehir": "Ankara", "calisma_sekli": "Ofis"}
]

def ilanlari_listele():
    return aktif_ilanlar

def ilanlari_filtrele(sehir=None, calisma_sekli=None):
    sonuclar = aktif_ilanlar
    if sehir:
        sonuclar = [ilan for ilan in sonuclar if ilan["sehir"].lower() == sehir.lower()]
    if calisma_sekli:
        sonuclar = [ilan for ilan in sonuclar if ilan["calisma_sekli"].lower() == calisma_sekli.lower()]
    return sonuclar

def ilani_sil(ilan_id):
    global aktif_ilanlar
    onceki_sayi = len(aktif_ilanlar)
    aktif_ilanlar = [ilan for ilan in aktif_ilanlar if ilan["id"] != ilan_id]
    return len(aktif_ilanlar) < onceki_sayi
