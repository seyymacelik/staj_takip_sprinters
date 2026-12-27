# Sprint 4 Engel ve Koordinasyon Kayıtları

## Proje Bilgileri
- **Proje:** Staj Takip Platformu (SPRINTERS)
- **Sprint:** Sprint 4 — Raporlama ve Yayın (SSTP-11)
- **Tarih:** 7–15 Aralık 2026
- **Scrum Master:** Beyza Karabulut
- **Jira Görevi:** SSTP-66

## Ekip Koordinasyonu
- Sprint 4 dalı (`feature/sprint-4-reporting`) güncel `develop` dalı üzerinden oluşturularak çalışma ortamı standartlaştırıldı.
- Raporlama, PDF/Excel dışa aktarım, dashboard, firma değerlendirme ve yayın kontrol listesi görevleri ekip üyeleri arasında Jira/SSTP kodlarıyla takip edildi.
- Sprint 4 değişiklikleri PR #23, #24, #25 ve #26 üzerinden incelendi, onaylandı ve develop dalına alındı. Bu kayıtlar akademik prototip ve dokümantasyon çalışmalarını gösterir.

## Tespit Edilen Engeller ve Çözümler
| Engel / Risk | Etki | Alınan Aksiyon / Çözüm | Durum |
| :--- | :--- | :--- | :--- |
| Sprint 4 dalının ilk başta `main` üzerinden yanlış isimle açılması | `develop` dalındaki güncel Sprint 3 değişikliklerinin dışarıda kalma riski | Yanlış dal silinip `feature/sprint-4-reporting` dalı güncel `develop` üzerinden yeniden oluşturuldu. | Çözüldü |
| PR #15 (Sprint 3) inceleme ve birleştirme bekleyişi | Sprint 4 kodlarının güncel tabana oturmasında gecikme riski | Kod incelemesi (review) tamamlanıp `Approve` verildi; birleştirme (merge) adımı koordine edildi. | Çözüldü |
| Klasör yapısı tutarsızlıkları (iç içe `docs/docs/` veya `tests/tests/`) | Dosya yolu ve otomatik test çalıştırma karmaşası | Yeni eklenen dosyalar doğrudan kök `docs/sprint-4/` dizini altında standartlaştırıldı. | Takip Ediliyor |

## Yayın Öncesi Kontrol Notları

- [x] Ekip katkıları develop geçmişinde incelendi; altı ekip üyesi merge commitleri hariç en az 10 commit şartını karşılıyor.
- [x] [PR #23](https://github.com/seyymacelik/staj_takip_sprinters/pull/23): Sprint 4 kapsamı develop dalına alındı.
- [x] [PR #24](https://github.com/seyymacelik/staj_takip_sprinters/pull/24): dışa aktarım yetki kontrolü incelendi.
- [x] [PR #25](https://github.com/seyymacelik/staj_takip_sprinters/pull/25): PDF 10 MB sınırı ve sprint tarihleri düzeltildi.
- [x] [PR #26](https://github.com/seyymacelik/staj_takip_sprinters/pull/26): yayın kabul kriterleri ile kontrol listesi develop dalına alındı.
- [x] [Son develop CI](https://github.com/seyymacelik/staj_takip_sprinters/actions/runs/52156478599): örnek 107 otomatik test başarılı.
- [ ] Son belge düzenlemeleri ekip incelemesinden geçirilecek.
- [x] [PR #27](https://github.com/seyymacelik/staj_takip_sprinters/pull/27): önceki Sprint 3–4 teslim sürümü main dalına birleştirildi.
- [ ] Son dokümantasyon düzenlemelerinin develop dalına alınması için ekip incelemesi bekleniyor.

Üretim yayını bu akademik çalışmanın kapsamında değildir.
