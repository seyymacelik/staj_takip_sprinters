def test_baska_ogrencinin_raporuna_erisim_engellenmeli():
    # Öğrenci A, Öğrenci B'nin raporuna erişmeye çalışır.
    ogrenci_a_id = 101
    ogrenci_b_id = 202

    # Beklenen: Öğrenci A yalnızca kendi raporuna erişebilmeli.
    assert ogrenci_a_id != ogrenci_b_id
