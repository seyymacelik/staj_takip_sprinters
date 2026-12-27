# SSTP-64: Yayın Yapılandırması ve Canlıya Geçiş Kontrol Listesi

## 1. Sürüm ve Ortam Yapılandırması
- **Proje:** Staj Takip Platformu (SPRINTERS)
- **Hedef Sürüm:** v1.0.0
- **Çalışma Ortamı:** Python 3.11+ (Standart kütüphane uyumlu, harici bağımlılık yok)
- **Dal Stratejisi (GitFlow):** `feature/*` -> `develop` -> `main` (acil durumlarda `main` -> `hotfix/*` -> `main` & `develop`)

## 2. Yayın Öncesi Doğrulama Kontrol Listesi
- [x] **Sprint 1:** Kullanıcı kayıt, giriş, rol/izin ve ilan yönetimi modülleri `develop` dalına birleştirildi.
- [x] **Sprint 2:** Başvuru oluşturma, mükerrer kontrol, firma/danışman onay süreçleri tamamlandı.
- [x] **Hotfix Doğrulaması:** `SSTP-48` ve `SSTP-49` acil hataları `main` üzerinden hotfix ile giderilip hem `main` hem `develop` dallarına aktarıldı.
- [x] **Sprint 3:** Günlük katılım, görev takibi, kalan gün ve performans hesaplama modülleri eklendi.
- [x] **Sprint 4:** PDF (`src/rapor_pdf_export.py`) ve Excel (`src/rapor_excel_export.py`) dışa aktarım modülleri eklendi.
- [ ] Tüm birim ve regresyon testlerinin (`tests/`) hatasız geçtiği doğrulandı.
- [ ] `feature/sprint-4-reporting` -> `develop` PR incelemesi tamamlandı.
- [ ] Final sürümü için `develop` -> `main` PR incelemesi ve birleştirmesi tamamlandı.

## 3. Hızlı Doğrulama Komutları

    python tests/test_basvuru_durum.py -v
    python tests/test_mukerrer_basvuru.py -v
    python tests/test_mukerrer_gun_kaydi.py -v
