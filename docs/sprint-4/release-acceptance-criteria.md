# Sprint 4 - Yayın Kabul Kriterleri

- **Sorumlu:** Gülbahar Kırgın (Product Owner)
- **Jira:** SSTP-65
- **Sprint:** 7–15 Aralık 2026
- **Son kontrol:** 28 Aralık 2026

## 1. Kabul kriterleri ve doğrulama durumu

Jira gereksinimlerini prototip dosyaları ve otomatik testlerle karşılaştırdık. Aşağıdaki durumlar çalışan bir üretim sisteminin kabulünü değil, ders kapsamındaki model ve prototip doğrulamasını ifade eder.

| Jira | Kabul kriteri | Prototip değerlendirmesi |
|---|---|---|
| SSTP-58 | Onaylanmış ve tamamlanmış staj için geçerli PDF (en fazla 10 MB) teslim edilebilmeli; durum Teslim Edildi olmalı. | Dosya yükleme, format ve boyut doğrulandı. Staj uygunluğu, teslim durumu ve bildirimlerin uçtan uca bağlanması senaryo düzeyinde. |
| SSTP-59 | Yetkili firma çalışanı ilgili öğrencinin zorunlu alanları eksiksiz değerlendirmesini kaydedebilmeli. | Yetkisiz öğrenci ve rol, zorunlu alanlar, geçerli kayıt ve mükerrer kayıt testleri başarılı. |
| SSTP-60 | Yetkili kullanıcı staj ve başvuru istatistiklerini filtreleyebilmeli. | Durum filtreleri ve özet hesapları test edildi; dashboard veri bağlantısı ve arayüz yetkileri senaryo düzeyinde. |
| SSTP-61 | PDF ve Excel çıktıları filtrelenen ve yetkili kayıtlarla eşleşmeli. | PDF ve Excel uyumlu CSV prototipi için tarih/durum, rol ve kayıt erişimi testleri başarılı; gerçek XLSX üretimi doğrulanmadı. |
| SSTP-62 | Teslimde öğrenci ve danışman bildirimi, son tarihten üç gün önce hatırlatma ve tekrar gönderim engeli. | Bellek içi bildirim ve zamanlayıcı modeli mevcut; hatırlatma ve tekrar engeli test edildi. Gerçek e-posta entegrasyonu yok. |
| SSTP-63 | Performans, güvenlik ve kullanıcı kabul senaryoları test seviyeleri ve beklenen sonuçlarıyla belgelenmeli; varsa örnek prototip testlerinin kanıtı sunulmalı. | Jira test planı ve örnek otomatik testler mevcut. Gerçek sistem kabulü, canlı güvenlik veya performans ölçümü yapılmadı; bu maddeler senaryo düzeyinde değerlendirildi. |
| SSTP-67 | PDF olmayan veya 10 MB sınırını aşan dosya reddedilmeli. | Geçersiz uzantı, PDF başlığı, bayt içeriği ve sınır değerleri test edildi; PR #25 ile 10 MB kuralı develop dalına alındı. |
| SSTP-68 | Geç teslim engellenmeli; yalnızca geçerli koordinatör istisnası kabul edilmeli. | Kabul senaryosu tanımlandı; yükleme modülünde bu kuralın otomatik uçtan uca testi doğrulanmadı. |
| SSTP-69 | Boş zorunlu değerlendirme alanları kaydı engellemeli ve eksik alan belirtilmeli. | Zorunlu alan ve hata mesajı testleri başarılı. |
| SSTP-70 | Tarih/durum filtreleri ile özet sayılar eşleşmeli; filtre sıfırlanınca genel toplam dönmeli. | Durum filtresi ve özet sayı testleri başarılı; tarih ve birleşik arayüz filtresi senaryo düzeyinde. |
| SSTP-71 | Yetkili filtrelenmiş kayıtlar PDF ve Excel çıktısında eksiksiz olmalı. | PDF ve CSV dışa aktarımında kayıt içeriği, filtre eşleşmesi ve eksik veri reddi testleri başarılı. |
| SSTP-72 | Teslime üç gün kala tek hatırlatma oluşturulmalı. | Zamanlayıcı testleri başarılı; gerçek e-posta gönderimi senaryo düzeyinde. |
| SSTP-73 | Yetkisiz kullanıcı başka öğrencinin raporunu indirememeli. | Örnek rapor indirme yetki testi başarılı; test içindeki model gerçek sunucu erişim denetimi değildir. |

## 2. Doğrulama kanıtları

- Jira Sprint 4 kayıtları (4 kullanıcı hikâyesi, 9 görev ve 7 hata kaydı) Tamamlandı durumunda; bu durum proje yönetimi çalışmasının kapanışını gösterir. SSTP-120 ve SSTP-121, SSTP-60 ve SSTP-61 kapsamından sonradan ayrıntılandırılmış hikâyelerdir; aynı efor ikinci kez sayılmaz.
- [PR #25](https://github.com/seyymacelik/staj_takip_sprinters/pull/25): tarih ve PDF sınırı düzeltmeleri Rojat Yündemli tarafından onaylandı ve develop dalına birleştirildi.
- [GitHub Actions – develop](https://github.com/seyymacelik/staj_takip_sprinters/actions/runs/52156478599): 27 Aralık 2026 tarihinde 107 otomatik test başarılı, 0 başarısız. Bu sonuç yalnızca çalıştırılan testleri kapsar.
- [PR #26](https://github.com/seyymacelik/staj_takip_sprinters/pull/26): kabul kriterleri ve yayın kontrol listesi onaylanıp develop dalına birleştirildi.
- [GitHub Issue #2](https://github.com/seyymacelik/staj_takip_sprinters/issues/2): SSTP-59 prototip test kanıtıyla kapatıldı.
- [PR #28](https://github.com/seyymacelik/staj_takip_sprinters/pull/28): akademik teslim dokümanları Şeyma Çelik tarafından onaylanıp develop dalına birleştirildi.
- [PR #29](https://github.com/seyymacelik/staj_takip_sprinters/pull/29): 27 Aralık 2026 tarihinde son main aktarımı tamamlandı.
- [GitHub Actions – main](https://github.com/seyymacelik/staj_takip_sprinters/actions/runs/52160930883): son main sürümünün otomatik test işi başarılıdır. Bu sonuç gerçek üretim kabulü değildir.

## 3. Yayın onayı koşulları

- [x] Kabul kriterleri ve kapsam gözden geçirildi.
- [x] Kritik hata senaryoları incelendi; doğrulanan ve senaryo düzeyinde kalan maddeler ayrıldı.
- [x] Otomatik test sonuçları değerlendirildi.
- [x] Jira ve GitHub kayıtları karşılaştırıldı.
- [x] Sprint 4 düzeltme PR'ı (#25) incelendi ve birleştirildi.
- [x] Önceki teslim sürümü [PR #27](https://github.com/seyymacelik/staj_takip_sprinters/pull/27) ile main dalına alındı.
- [x] PR #28 dokümantasyon incelemesi tamamlandı ve PR #29 ile main sürümü güncellendi.
- [x] Main sürümünün CI sonucu doğrulandı.
- [ ] Bu son belge güncellemelerinin ekip incelemesi, güncel Jira raporları ve teslim paketi karşılaştırması tamamlanacak.
- [ ] Nihai akademik teslim onayı ekip tarafından kaydedilecek.

## 4. Yayın kararı

Eğitim amaçlı prototipin incelenen kapsamı için final teslim hazırlığı yapılabilir. Main teslim sürümü aktarılmış ve CI kontrolü başarıyla tamamlanmıştır. Nihai akademik teslim onayı, bu güncel belgeler ekip tarafından incelendikten ve teslim paketi karşılaştırıldıktan sonra verilecektir. Senaryo düzeyinde kalan işlevler gerçek uygulama kabulü veya üretim yayını olarak gösterilmemelidir.
