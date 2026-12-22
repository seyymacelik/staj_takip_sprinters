"""SSTP-26: Staj başvuru formu (bellek içi prototip)."""

ZORUNLU_ALANLAR = ["ad_soyad", "ogrenci_no", "eposta", "ilan_id"]

TASLAKLAR = {}
BASVURULAR = []


def eksik_alanlar(form):
    return [alan for alan in ZORUNLU_ALANLAR if not str(form.get(alan, "")).strip()]


def taslak_kaydet(ogrenci_no, form):
    TASLAKLAR[ogrenci_no] = dict(form)


def gonder(form):
    eksik = eksik_alanlar(form)
    if eksik:
        raise ValueError("Zorunlu alanlar eksik: " + ", ".join(eksik))
    BASVURULAR.append(dict(form))
    TASLAKLAR.pop(form["ogrenci_no"], None)
