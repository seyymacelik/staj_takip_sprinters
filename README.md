
# Staj Takip Platformu | SPRINTERS

## 1. Proje Hakkında

Bu proje, Düzce Üniversitesi Yönetim Bilişim Sistemleri Bölümü
YBS471 Yazılım Yönetimi dersi kapsamında SPRINTERS ekibi tarafından
hazırlanmıştır.

Staj Takip Platformu; öğrencilerin, akademik danışmanların, firma
yetkililerinin ve staj koordinatörlerinin staj süreçlerini merkezi
bir sistem üzerinden yönetebilmesini amaçlayan bir yazılım projesidir.

Proje kapsamında yazılım geliştirme yaşam döngüsü, çevik proje
yönetimi, gereksinim analizi, sprint planlama, versiyon kontrolü,
test yönetimi ve ekip koordinasyonu süreçleri ele alınmıştır.

Proje eğitim amaçlı bir prototip ve yazılım yönetimi süreç
simülasyonudur. Üretim ortamında kullanıma hazır bir sistem
sunma amacı taşımamaktadır.

## 2. Projenin Amaçları

- Staj süreçlerinin dijital ortamda yönetilmesini modellemek.
- Öğrenci, danışman, firma ve koordinatör arasındaki bilgi akışını düzenlemek.
- Staj başvurularının ve değerlendirmelerinin takibini sağlamak.
- Yazılım geliştirme süreçlerini Scrum metodolojisiyle yönetmek.
- Jira ve GitHub üzerinden görev ve değişiklik takibi gerçekleştirmek.
- Yazılım kalite güvencesi ve test yönetimi süreçlerini uygulamak.

## 3. Proje Ekibi

**Ekip Adı: SPRINTERS**

| Ekip Üyesi | Sprint 1–3 | Sprint 4 |
| --- | --- | --- |
| Şeyma Çelik | Developer | Developer |
| Gülbahar Kırğın | Developer | Product Owner |
| Beyza Karabulut | Developer / Test | Scrum Master |
| Ceyda Tatar | Product Owner | Developer / Test |
| Rojat Yündemli | Developer | Developer |
| Elif Nur Sönmez | Scrum Master | Developer |

Ekip üyelerinin sprint bazındaki görevleri, sorumlulukları ve
Scrum rolleri ilgili sprint planlama dokümanlarında belirtilmiştir.

## 4. Proje Kapsamı

### Öğrenci Modülü

- Kullanıcı kaydı ve giriş işlemleri
- Staj ilanlarının görüntülenmesi
- Staj başvurusu oluşturma
- Başvuru durumunun takibi
- Staj günlerinin kaydedilmesi
- Staj raporunun yüklenmesi

### Firma Yetkilisi Modülü

- Staj ilanı oluşturma ve düzenleme
- Öğrenci başvurularının değerlendirilmesi
- Stajyer değerlendirme formunun doldurulması

### Akademik Danışman Modülü

- Öğrenci staj süreçlerinin takibi
- Staj raporlarının değerlendirilmesi
- Öğrenci ilerleme durumunun incelenmesi

### Koordinatör Modülü

- Staj süreçlerinin genel yönetimi
- Başvuru ve ilan süreçlerinin kontrolü
- İstatistiklerin görüntülenmesi
- Raporlama ve dışa aktarım süreçleri

## 5. Proje Yönetim Metodolojisi

Proje, Agile yaklaşımı ve Scrum metodolojisi esas alınarak
dört sprint kapsamında planlanmıştır.

Proje yönetiminde aşağıdaki Scrum bileşenleri kullanılmıştır:

- Product Backlog
- Sprint Backlog
- Sprint Planning
- Daily Scrum
- Sprint Review
- Sprint Retrospective
- Definition of Done
- Acceptance Criteria
- Story Point

Görevlerin takibi, önceliklendirilmesi ve sprint yönetimi Jira
üzerinden; versiyon kontrolü ve değişiklik yönetimi GitHub
üzerinden yürütülmektedir.

## 6. Sprint Planı

| Sprint | Planlanan tarih (2026) | Kapsam |
| --- | --- | --- |
| Sprint 1 | 28 Ekim – 10 Kasım | Kullanıcı, rol ve staj ilanı yönetimi (SSTP-3) |
| Sprint 2 | 12–24 Kasım | Staj başvuruları ve başvuru değerlendirme (SSTP-5) |
| Sprint 3 | 29 Kasım – 7 Aralık | Staj takibi ve değerlendirme (SSTP-9) |
| Sprint 4 | 7–15 Aralık | Raporlama, bildirimler ve yayın hazırlığı (SSTP-11) |

Her sprint kapsamında gereksinimler, görev dağılımları,
kabul kriterleri, hata senaryoları ve sprint değerlendirmeleri
ilgili proje dokümanlarında ele alınmıştır.

## 7. Kullanılan Araçlar ve Teknolojiler

| Araç / Teknoloji | Kullanım Amacı |
| --- | --- |
| Jira | Proje, görev, sprint ve hata yönetimi |
| GitHub | Versiyon kontrolü ve ekip iş birliği |
| Git | Kaynak kod değişikliklerinin takibi |
| Python | Prototip modüllerinin geliştirilmesi |
| Pytest | Test senaryolarının uygulanması |
| Streamlit | Arayüz ve dashboard prototipi |
| GitHub Actions | Sürekli entegrasyon süreçleri |
| Markdown | Teknik dokümantasyon |

## 8. Repository Yapısı

```text
staj_takip_sprinters/
|
|-- docs/
|   |-- sprint-1/
|   |-- sprint-2/
|   |-- sprint-3/
|   |-- sprint-4/
|
|-- src/
|-- tests/
|-- .github/
|-- README.md
```

| Dizin | Açıklama |
| --- | --- |
| docs/ | Sprint ve proje yönetimi dokümanları |
| src/ | Prototip kaynak kodları |
| tests/ | Yazılım test senaryoları |
| .github/ | GitHub Actions yapılandırmaları |
| README.md | Proje tanıtımı ve genel dokümantasyon |

## 9. Branch Yönetim Stratejisi

Proje kapsamında değişikliklerin kontrollü şekilde
yönetilebilmesi için branch tabanlı çalışma yaklaşımı
benimsenmiştir.

| Branch | Kullanım Amacı |
| --- | --- |
| main | Ana proje sürümü |
| develop | Geliştirme çalışmalarının birleştirilmesi |
| feature/sprint-1-auth-roles | Sprint 1 çalışmaları |
| feature/sprint-2-applications | Sprint 2 çalışmaları |
| feature/sprint-3-internship-tracking | Sprint 3 çalışmaları |
| feature/sprint-4-reporting | Sprint 4 çalışmaları |
| docs/sprint-4-release-review | Yayın kabul kriterleri ve kontrol listesi |
| docs/final-documentation-review | Akademik teslim öncesi dokümantasyon düzenlemeleri |
| ci/github-actions | CI yapılandırması |
| fix/* | Hata ve bakım düzeltmeleri |
| hotfix/* | Tespit edilen hataların düzeltilmesi |

Geliştirme çalışmalarının feature branch'lerinde yürütülmesi,
Pull Request üzerinden incelenmesi ve develop branch'ine
aktarılması esas alınmıştır.

## 10. Commit Mesajı Standardı

Commit mesajlarında Jira görevleriyle izlenebilirlik
sağlanması amacıyla aşağıdaki standart benimsenmiştir:

```text
<tip>(<Jira-ID>): <kısa açıklama>
```

### Commit Türleri

| Tür | Açıklama |
| --- | --- |
| feat | Yeni özellik |
| fix | Hata düzeltmesi |
| hotfix | Acil hata düzeltmesi |
| docs | Dokümantasyon değişikliği |
| test | Test ekleme veya düzenleme |
| refactor | Kod yapısının iyileştirilmesi |
| style | Biçimsel düzenleme |
| chore | Genel proje bakım işlemleri |

### Örnek Commit Mesajları

```text
feat(SSTP-27): staj basvuru modulu eklendi
fix(SSTP-49): basvuru durum kontrolu duzeltildi
test(SSTP-67): PDF dogrulama testleri eklendi
docs(SSTP-66): sprint dokumanlari guncellendi
```

## 11. Pull Request ve Code Review Süreci

Pull Request süreçlerinde aşağıdaki kriterler esas alınmaktadır:

- Değişikliklerin ilgili Jira göreviyle ilişkilendirilmesi.
- Değişiklik kapsamının açıklanması.
- Kod ve doküman değişikliklerinin incelenmesi.
- Tespit edilen hataların kayıt altına alınması.
- Test senaryolarının değerlendirilmesi.
- Uygun değişikliklerin ilgili branch'e aktarılması.

Code Review kayıtları GitHub Pull Request ekranlarından
takip edilmektedir.

## 12. Test ve Kalite Güvencesi

Proje kapsamında yazılım kalite güvencesi süreçlerini
modellemek amacıyla aşağıdaki test seviyeleri ele alınmıştır:

| Test Seviyesi | Amaç |
| --- | --- |
| Birim Testi | Fonksiyonların bağımsız olarak değerlendirilmesi |
| Entegrasyon Testi | Modüller arasındaki etkileşimin değerlendirilmesi |
| Sistem Testi | Sistem gereksinimlerinin değerlendirilmesi |
| Kabul Testi | Kullanıcı beklentilerinin değerlendirilmesi |

Test senaryoları kapsamında kullanıcı girişi, yetkilendirme,
staj ilanı yönetimi, başvuru işlemleri, staj takibi, PDF
doğrulama ve raporlama süreçleri ele alınmıştır.

Test sonuçları ve hata kayıtları ilgili Jira görevleri ve
GitHub dosyaları üzerinden takip edilmektedir.

Ders için seçilen üç temel test senaryosu: kalan staj günü hesabı (birim), firma onayı ve durum takibi (entegrasyon), uçtan uca staj başvurusu (sistem). Çalıştırılmamış senaryolar test planı olarak değerlendirilir. [Son develop CI sonucu](https://github.com/seyymacelik/staj_takip_sprinters/actions/runs/52156478599) 107 başarılı örnek otomatik testtir; tam bir çalışan uygulamanın kabulü değildir.

## 13. Hata Yönetimi

Proje kapsamında örnek hata senaryoları ve prototipte gözlemlenen bulgular Jira üzerinde Bug kayıtlarıyla takip edilmektedir. Doğrulanmamış senaryolar gerçek hata veya başarılı regresyon testi olarak gösterilmez.

Hata yönetiminde aşağıdaki bilgiler esas alınmaktadır:

- Hata açıklaması
- Beklenen sonuç
- Gerçekleşen sonuç
- Severity
- Priority
- İlgili User Story
- Sorumlu ekip üyesi
- İlgili sprint
- Hata durumu

Hata düzeltmelerinin ilgili Jira kayıtlarıyla
ilişkilendirilmesi amaçlanmaktadır.

## 14. Definition of Done

Bir görevin tamamlanmış kabul edilmesi için aşağıdaki
kriterler esas alınmaktadır:

- Görev kapsamının karşılanması.
- Kabul kriterlerinin değerlendirilmesi.
- İlgili test senaryolarının hazırlanması.
- Gerekli dokümantasyonun güncellenmesi.
- Jira görev durumunun güncellenmesi.
- Gerekli GitHub commit ve Pull Request kayıtlarının oluşturulması.
- Tespit edilen eksikliklerin kayıt altına alınması.

## 15. Yazılım Maliyet ve Efor Tahmini

Projenin yazılım büyüklüğü, geliştirme eforu ve tahmini
süresinin değerlendirilmesinde KLOC ve COCOMO yaklaşımı
ele alınmıştır.

Hesaplamalarda kullanılan varsayımlar ve tahmini değerler
proje raporunda açıklanmaktadır.

Bu hesaplamalar akademik değerlendirme amaçlıdır ve gerçek
bir ticari yazılım projesinin kesin maliyetini temsil etmez.

## 16. Proje Dokümantasyonu

- [Sprint 1 Dokümanları](docs/sprint-1/)
- [Sprint 2 Dokümanları](docs/sprint-2/)
- [Sprint 3 Dokümanları](docs/sprint-3/)
- [Sprint 4 Dokümanları](docs/sprint-4/)
- [Kaynak Kodlar](src/)
- [Test Dosyaları](tests/)

Sprint dokümanlarında görev dağılımları, sprint hedefleri, gereksinimler, kabul kriterleri ve koordinasyon kayıtları yer almaktadır. Ders tesliminde ayrıca her sprintin Planning, Daily Standup, Review ve Retrospektif dokümanları değerlendirilir.

- [Sprint 4 yayın kabul kriterleri](docs/sprint-4/release-acceptance-criteria.md)
- [Sprint 4 yayın kontrol listesi](docs/sprint-4/yayin-kontrol-listesi.md)

**Teslim kapsamı:** Proje yönetimi simülasyonu, gereksinim ve test tasarımı, örnek prototipler ile Jira/GitHub çalışma geçmişidir. Çalışan üretim uygulaması veya canlı dağıtım kapsam dışıdır.

## 17. Proje Bağlantıları

- [GitHub Repository](https://github.com/seyymacelik/staj_takip_sprinters)
- [Jira Projesi](https://seyycelik-232211006.atlassian.net/browse/SSTP)
- [Pull Requests](https://github.com/seyymacelik/staj_takip_sprinters/pulls)
- [GitHub Issues](https://github.com/seyymacelik/staj_takip_sprinters/issues)
- [GitHub Actions](https://github.com/seyymacelik/staj_takip_sprinters/actions)

---

**SPRINTERS**

Düzce Üniversitesi

Yönetim Bilişim Sistemleri Bölümü

YBS471 Yazılım Yönetimi

2026–2027 Güz Dönemi
