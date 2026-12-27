# SSTP-41: Performans değerlendirme sonuçlarının hesaplanması

from datetime import date


def performans_ortalamasi_hesapla(puanlar):
    if not puanlar:
        raise ValueError("Değerlendirme puanları boş olamaz.")

    for puan in puanlar.values():
        if type(puan) is not int or not 1 <= puan <= 5:
            raise ValueError("Puanlar 1 ile 5 arasında olmalıdır.")

    return round(sum(puanlar.values()) / len(puanlar), 2)


def performans_sonucu_olustur(ogrenci_no, danisman_id, puanlar):
    ortalama = performans_ortalamasi_hesapla(puanlar)

    return {
        "ogrenci_no": ogrenci_no,
        "danisman_id": danisman_id,
        "tarih": date.today().isoformat(),
        "puanlar": puanlar.copy(),
        "ortalama": ortalama
    }
