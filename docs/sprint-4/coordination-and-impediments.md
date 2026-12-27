# Sprint 4 Engel ve Koordinasyon Kayıtları

## Proje Bilgileri
- **Proje:** Staj Takip Platformu (SPRINTERS)
- **Sprint:** Sprint 4 — Raporlama ve Yayın (SSTP-11)
- **Tarih:** 12–25 Aralık 2026
- **Scrum Master:** Beyza Karabulut
- **Jira Görevi:** SSTP-66

## Ekip Koordinasyonu
- Sprint 4 dalı (`feature/sprint-4-reporting`) güncel `develop` dalı üzerinden oluşturularak çalışma ortamı standartlaştırıldı.
- Raporlama, PDF/Excel dışa aktarım, dashboard, firma değerlendirme ve yayın kontrol listesi görevleri ekip üyeleri arasında Jira/SSTP kodlarıyla takip edildi.
- Pull Request (PR) süreçlerinde kod inceleme (review) ve onay adımlarının tamamlanmadan birleştirme (merge) yapılmaması kuralı uygulandı.

## Tespit Edilen Engeller ve Çözümler
| Engel / Risk | Etki | Alınan Aksiyon / Çözüm | Durum |
| :--- | :--- | :--- | :--- |
| Sprint 4 dalının ilk başta `main` üzerinden yanlış isimle açılması | `develop` dalındaki güncel Sprint 3 değişikliklerinin dışarıda kalma riski | Yanlış dal silinip `feature/sprint-4-reporting` dalı güncel `develop` üzerinden yeniden oluşturuldu. | Çözüldü |
| PR #15 (Sprint 3) inceleme ve birleştirme bekleyişi | Sprint 4 kodlarının güncel tabana oturmasında gecikme riski | Kod incelemesi (review) tamamlanıp `Approve` verildi; birleştirme (merge) adımı koordine edildi. | Çözüldü |
| Klasör yapısı tutarsızlıkları (iç içe `docs/docs/` veya `tests/tests/`) | Dosya yolu ve otomatik test çalıştırma karmaşası | Yeni eklenen dosyalar doğrudan kök `docs/sprint-4/` dizini altında standartlaştırıldı. | Takip Ediliyor |

## Yayın Öncesi Kontrol Notları
- Tüm ekip üyelerinin `SSTP` kodlu commit'lerini kendi GitHub hesaplarıyla `feature/sprint-4-reporting` dalında tamamlaması.
- Sprint 4 PR'ının (`feature/sprint-4-reporting` → `develop`) inceleme ve onay sonrası birleştirilmesi.
- Nihai sürüm için `develop` → `main` PR'ının açılması.
