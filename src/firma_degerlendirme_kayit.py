
# SSTP-59: Firma Degerlendirme Kayit Modulu

from .firma_degerlendirme_form import firma_degerlendirme_formu
from datetime import datetime

degerlendirmeler = []


def degerlendirme_kaydet(
    kullanici_rolu,
    firma_id,
    ogrenci_no,
    performans,
    devam_durumu,
    is_disiplini,
    aciklama,
    yetkili_ogrenciler
):
    form = firma_degerlendirme_formu(
        kullanici_rolu,
        firma_id,
        ogrenci_no,
        performans,
        devam_durumu,
        is_disiplini,
        aciklama
    )

    if form["ogrenci_no"] not in {
        str(no).strip() for no in yetkili_ogrenciler
    }:
        raise PermissionError(
            "Firma bu ogrenciyi degerlendirme yetkisine sahip degil."
        )

    for kayit in degerlendirmeler:
        if (
            kayit["firma_id"] == form["firma_id"]
            and kayit["ogrenci_no"] == form["ogrenci_no"]
        ):
            raise ValueError(
                "Bu ogrenci icin daha once degerlendirme yapilmis."
            )

    yeni_id = max(
        (kayit["id"] for kayit in degerlendirmeler),
        default=0
    ) + 1

    yeni_kayit = {
        "id": yeni_id,
        **form,
        "degerlendirme_tarihi": datetime.now().isoformat()
    }

    degerlendirmeler.append(yeni_kayit)
    return yeni_kayit


def degerlendirmeleri_listele(kullanici_rolu, firma_id):
    if kullanici_rolu != "firma":
        raise PermissionError("Yetkisiz erisim.")

    return [
        kayit.copy() for kayit in degerlendirmeler
        if kayit["firma_id"] == str(firma_id).strip()
    ]
