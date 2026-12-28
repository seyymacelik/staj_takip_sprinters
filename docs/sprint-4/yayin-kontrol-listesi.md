# SSTP-64: Yayın Hazırlığı ve Dağıtım Kontrol Listesi

- **Proje:** Staj Takip Platformu (SPRINTERS)
- **Sorumlu:** Rojat Yündemli
- **Sprint:** 7–15 Aralık 2026
- **Son kontrol:** 28 Aralık 2026
- **Hedef sürüm:** v1.0.0 (akademik teslim; henüz yayımlandığı anlamına gelmez)

## 1. Sürüm ve ortam yapılandırması

- GitHub Actions CI: Ubuntu, Python 3.12, Pytest (`.github/workflows/ci.yml`).
- Dashboard görsel prototipi ayrıca Streamlit gerektirir. CI otomatik testleri dashboard'un gerçek arayüzünü çalıştırmaz.
- PDF ve Excel uyumlu CSV dışa aktarım prototipleri standart Python kütüphanelerini kullanır.
- Dal stratejisi: çalışma dalı → develop → main. Güncellemeler Pull Request, inceleme ve otomatik test kontrolü ile birleştirilir.
- Proje eğitim amaçlı olduğundan üretim sunucusuna dağıtım, canlı veri ve gerçek e-posta gönderimi bu teslimin kapsamı dışındadır.

## 2. Yayın öncesi doğrulama kontrol listesi

- [x] **Sprint 1:** Kullanıcı kayıt, giriş, rol/izin ve ilan yönetimi prototipleri develop dalında mevcut.
- [x] **Sprint 2:** Başvuru oluşturma, mükerrer kontrol ve firma/danışman onay süreçleri prototipleri mevcut.
- [x] **Hotfix:** SSTP-48 ve SSTP-49 hata senaryoları için düzeltme kayıtları [Pull Request geçmişinde](https://github.com/seyymacelik/staj_takip_sprinters/pulls?q=is%3Apr+is%3Aclosed) takip edildi.
- [x] **Sprint 3:** Günlük katılım, görev takibi, kalan gün ve performans hesaplama modülleri eklendi.
- [x] **Sprint 4:** Raporlama, bildirim, değerlendirme, PDF ve Excel uyumlu CSV prototipleri develop dalına alındı.
- [x] Sprint 4 düzeltme PR'ı #25 onaylandı ve develop dalına birleştirildi; 10 MB sınırı ve sprint tarihleri güncellendi.
- [x] Develop dalındaki son CI sonucu: 107 test başarılı, 0 başarısız.
- [x] Kabul kriterlerinin doğrulama durumu [SSTP-65 dokümanında](release-acceptance-criteria.md) kayıt altına alındı.
- [x] [PR #26](https://github.com/seyymacelik/staj_takip_sprinters/pull/26): yayın kabul kriterleri ve kontrol listesi develop dalına birleştirildi.
- [x] [PR #27](https://github.com/seyymacelik/staj_takip_sprinters/pull/27): önceki Sprint 3 ve 4 teslim sürümü main dalına birleştirildi (27 Aralık).
- [x] [PR #28](https://github.com/seyymacelik/staj_takip_sprinters/pull/28): akademik teslim öncesi dokümantasyon düzenlemeleri Şeyma Çelik tarafından onaylandı ve develop dalına birleştirildi.
- [x] [PR #29](https://github.com/seyymacelik/staj_takip_sprinters/pull/29): 27 Aralık 2026 tarihinde son teslim sürümü main dalına aktarıldı.
- [x] Main dalındaki [CI çalışması](https://github.com/seyymacelik/staj_takip_sprinters/actions/runs/52160930883) başarıyla tamamlandı. Main ve develop arasında dosya farkı bulunmadığı kontrol edildi.
- [x] 28 Aralık tarihinde 74 hikâye, görev ve hata kaydının planlanan bitiş tarihleri ilgili sprintin bitişiyle uyumlu hale getirildi. Gerçek tamamlanma tarihleri değiştirilmedi.
- [ ] Güncel kontrol listesi ve kabul kriterleri değişikliklerinin ekip incelemesi; Jira raporları ve teslim belgelerinin son karşılaştırması yapılacak.
- [ ] Ekip nihai akademik teslim onayını kaydedecek; istenirse v1.0.0 etiketi oluşturulacak.

## 3. Doğrulama komutları

Proje kök dizininde Python 3.12 ile:

```bash
python -m pip install pytest
python -m pytest
```

[Develop CI](https://github.com/seyymacelik/staj_takip_sprinters/actions/runs/52156478599) ve [main CI](https://github.com/seyymacelik/staj_takip_sprinters/actions/runs/52160930883) çalışmaları başarılıdır. 107 test bilgisi kayıt altına alınan develop çalıştırmasındaki örnek testleri ifade eder.

## 4. Akademik teslim ve dağıtım planı

1. Develop dalındaki değişikliklerin incelenmesi, güncel README'nin korunması ve final PR'ının açılması.
2. GitHub Actions kontrollerinin ve bağımsız ekip incelemesinin başarıyla tamamlanması.
3. PR'ın main dalına birleştirilmesi ve main dalında CI çalışmasının tekrar doğrulanması.
4. Jira sprint raporları, GitHub bağlantıları ve dokümanların teslim paketiyle karşılaştırılması.
5. Ekip onayı sonrasında teslim sürümünün sabitlenmesi. Gerçek üretim dağıtımı yapılmayacaktır.

## 5. Geri dönüş planı

- Son PR öncesinde mevcut main commit kimliği kaydedilir.
- Birleştirme sonrasında CI başarısız olursa veya belge bağlantıları bozulursa teslim durdurulur; hata Jira'da kaydedilir.
- Gerekirse hatalı birleştirme GitHub Revert işlemiyle yeni PR üzerinden geri alınır. Geçmiş commitler silinmez ve force push yapılmaz.
- Düzeltme önce develop dalında incelenir ve test edilir; sonra yeniden main dalına aktarılır.

**Mevcut durum (28 Aralık 2026):** PR #28 onaylandı, PR #29 ile son teslim sürümü main dalına aktarıldı ve main CI başarılı oldu. Bu son kontrol belgesinin güncellenmesi, Jira raporlarının teslim belgeleriyle karşılaştırılması ve ekip nihai akademik teslim onayı henüz tamamlanmış sayılmaz. Üretim ortamına dağıtım yapılmamıştır.
