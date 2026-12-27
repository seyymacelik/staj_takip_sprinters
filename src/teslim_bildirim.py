
# SSTP-62: Rapor Teslim Bildirim Modulu

from datetime import datetime

bildirimler = []


def bildirim_olustur(alici_id, rapor_id, bildirim_turu, mesaj):
    if any(
        deger is None or not str(deger).strip()
        for deger in [alici_id, rapor_id, bildirim_turu, mesaj]
    ):
        raise ValueError("Bildirim alanlari zorunludur.")

    alici_id = str(alici_id).strip()
    rapor_id = str(rapor_id).strip()

    for bildirim in bildirimler:
        if (
            bildirim["alici_id"] == alici_id
            and bildirim["rapor_id"] == rapor_id
            and bildirim["tur"] == bildirim_turu
        ):
            return None

    yeni_id = max(
        (b["id"] for b in bildirimler),
        default=0
    ) + 1

    yeni_bildirim = {
        "id": yeni_id,
        "alici_id": alici_id,
        "rapor_id": rapor_id,
        "tur": bildirim_turu,
        "mesaj": mesaj,
        "tarih": datetime.now().isoformat(),
        "okundu": False
    }

    bildirimler.append(yeni_bildirim)
    return yeni_bildirim


def teslim_bildirimi_gonder(
    ogrenci_no, danisman_id, rapor_id
):
    if any(
        deger is None or not str(deger).strip()
        for deger in [ogrenci_no, danisman_id, rapor_id]
    ):
        raise ValueError("Teslim bilgileri zorunludur.")

    ogrenci_bildirimi = bildirim_olustur(
        ogrenci_no,
        rapor_id,
        "teslim_ogrenci",
        "Staj raporunuz basariyla teslim edildi."
    )

    danisman_bildirimi = bildirim_olustur(
        danisman_id,
        rapor_id,
        "teslim_danisman",
        f"{ogrenci_no} numarali ogrenci raporunu teslim etti."
    )

    return [
        b for b in [ogrenci_bildirimi, danisman_bildirimi]
        if b is not None
    ]


def bildirimleri_listele(alici_id):
    return [
        b.copy() for b in bildirimler
        if b["alici_id"] == str(alici_id).strip()
    ]
