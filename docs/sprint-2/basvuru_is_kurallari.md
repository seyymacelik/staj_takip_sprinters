# Sprint 2 – Staj Başvuru İş Kuralları

## 1. Proje Bilgileri

- **Proje:** Staj Takip Platformu
- **Takım:** SPRINTERS
- **Sprint:** Sprint 2
- **Sprint Adı:** Staj Başvuru ve Onay Süreci
- **Sprint Tarihleri:** 12.11.2026 – 24.11.2026
- **Epic:** SSTP-5 – Staj Başvuru ve Onay Süreci
- **Sorumlu:** Ceyda Tatar
- **İlgili Jira Görevi:** SSTP-32 – Gereksinimleri ve kabul kriterlerini belirleme

## 2. Sprint Amacı

Bu sprintin amacı, öğrencilerin staj ilanlarına başvuru yapabilmesini, firmaların kendilerine gelen başvuruları görüntüleyerek değerlendirebilmesini ve öğrencilerin başvuru sonuçlarını takip edebilmesini sağlayacak sürecin gereksinimlerini belirlemektir.

Başvuru ve değerlendirme işlemlerinin yetkilendirilmiş kullanıcılar tarafından gerçekleştirilmesi ve başvuru durumlarının doğru şekilde takip edilmesi hedeflenmektedir.

## 3. Sprint Kapsamı

Sprint 2 kapsamında aşağıdaki işlemler ele alınacaktır:

- Staj başvuru formunun oluşturulması.
- Öğrencinin staj ilanına başvuru yapması.
- Firmanın kendi ilanlarına yapılan başvuruları görüntülemesi.
- Firmanın başvuruları onaylaması veya reddetmesi.
- Öğrencinin başvuru sonucunu görüntülemesi.
- Başvuru ve onay sürecinin test edilmesi.

## 4. Kullanıcı Rolleri

### 4.1. Öğrenci
- Staj ilanlarını görüntüler.
- Uygun olduğu ilana başvuru yapar.
- Başvuru bilgilerini görüntüler.
- Kendi başvurularının durumunu takip eder.

### 4.2. Firma Yetkilisi
- Kendi firmasına ait staj ilanlarına yapılan başvuruları görüntüler.
- Yetkisi bulunan başvuruları değerlendirir.
- Başvuruyu onaylar veya reddeder.
- Reddedilen başvurular için ret gerekçesini kaydeder.

### 4.3. Akademik Danışman
- Sorumlu olduğu öğrencilerin başvurularını inceleyebilir.
- Yetkisi kapsamında başvuru değerlendirme sürecine katılır.
- Ret işlemlerinde gerekçenin belirtilmesini sağlar.

## 5. Başvuru Sürecine İlişkin İş Kuralları

1. Öğrenci, başvuru yapabilmek için gerekli alanları içeren başvuru formunu doldurmalıdır.
2. Zorunlu alanları eksik olan başvurular kabul edilmemelidir.
3. Geçersiz veya hatalı bilgiler içeren başvurular sistem tarafından reddedilmelidir.
4. Her başvuru belirli bir öğrenci ve staj ilanı ile ilişkilendirilmelidir.
5. Aynı aktif dönem içerisinde aynı ilana yönelik birden fazla aktif başvuru yapılması engellenmelidir.
6. Yeni oluşturulan başvurunun ilk durumu **Taslak** olmalıdır.
7. Firma yetkilisi yalnızca kendi firmasına ait ilanlara yapılan başvuruları görüntüleyebilmelidir.
8. Öğrenci yalnızca kendi başvurularını görüntüleyebilmelidir.
9. Başvuru değerlendirme işlemleri yalnızca yetkili kullanıcılar tarafından yapılmalıdır.
10. Başvuru reddedildiğinde ret gerekçesi sistemde saklanmalıdır.
11. Geçersiz başvuru durumu geçişlerine izin verilmemelidir.
12. Başvuru durumu değiştiğinde öğrenci güncel durumu görüntüleyebilmelidir.

## 6. Başvuru Durumları

| Durum | Açıklama |
|---|---|
| Taslak | Yeni oluşturulan başvurunun başlangıç durumudur. |
| Beklemede | Değerlendirme için bekleyen başvuruyu ifade eder. |
| Onaylandı | Yetkili değerlendirme sonucunda kabul edilen başvurudur. |
| Reddedildi | Yetkili değerlendirme sonucunda kabul edilmeyen başvurudur. |

**Not:** Başvurunun ilk durumu Jira gereksinimlerinde Taslak olarak belirtilmiştir. Diğer durumların hangi işlemle ve hangi yetkiyle değişeceği, onay sürecinin kabul kriterlerinde ayrıca ele alınacaktır.

## 7. İlgili Jira Görevleri

| Jira Görevi | Sorumlu | Açıklama |
|---|---|---|
| SSTP-26 | Şeyma Çelik | Başvuru formunun oluşturulması |
| SSTP-27 | Rojat Yündemli | Öğrencinin staj ilanına başvurması |
| SSTP-28 | Gülbahar Kırğın | Firmanın başvuruyu görüntülemesi |
| SSTP-29 | Gülbahar Kırğın | Firmanın başvuruyu onaylaması veya reddetmesi |
| SSTP-30 | Rojat Yündemli | Öğrencinin başvuru sonucunu görüntülemesi |
| SSTP-31 | Beyza Karabulut | Sürecin test edilmesi |
| SSTP-32 | Ceyda Tatar | Gereksinimlerin ve kabul kriterlerinin belirlenmesi |
| SSTP-33 | Elif Nur Sönmez | Sprint ve Jira takibi |

## 8. Beklenen Sonuç

Sprint 2 sonunda öğrencilerin staj ilanlarına başvurabilmesi, firmaların başvuruları görüntüleyip değerlendirebilmesi ve öğrencilerin başvuru sonuçlarını takip edebilmesi için gerekli iş kurallarının ve gereksinimlerin tanımlanmış olması beklenmektedir.

Bu doküman, başvuru ve onay sürecinin geliştirilmesi sırasında ekip üyelerine rehberlik etmesi amacıyla hazırlanmıştır.

## 9. Kaynak

- Jira Epic: SSTP-5 – Staj Başvuru ve Onay Süreci
- Jira Görevi: SSTP-32 – Gereksinimleri ve kabul kriterlerini belirleme
- Jira Projesi: SSTP
