# Sprint 2 – Onay Süreci Kabul Kriterleri

## 1. Proje Bilgileri

- **Proje:** Staj Takip Platformu
- **Takım:** SPRINTERS
- **Sprint:** Sprint 2
- **Sprint Adı:** Staj Başvuru ve Onay Süreci
- **Sprint Tarihleri:** 12.11.2026 – 24.11.2026
- **Epic:** SSTP-5 – Staj Başvuru ve Onay Süreci
- **Sorumlu:** Ceyda Tatar
- **İlgili Jira Görevi:** SSTP-32 – Gereksinimleri ve kabul kriterlerini belirleme

## 2. Amaç

Bu dokümanın amacı, öğrencilerin staj başvurularının firmalar tarafından değerlendirilmesi ve başvuru sonuçlarının öğrenciler tarafından takip edilmesi sürecinde sağlanması gereken kabul kriterlerini tanımlamaktır.

Belirlenen kriterler, geliştirme ve test aşamalarında sistemin beklenen davranışlarını kontrol etmek için kullanılacaktır.

## 3. Başvuru Formu Kabul Kriterleri

**İlgili Jira Görevi:** SSTP-26 – Başvuru formunun oluşturulması

- Başvuru formunda gerekli bilgi alanları bulunmalıdır.
- Zorunlu alanlar doldurulmadan başvuru tamamlanamamalıdır.
- Hatalı veya geçersiz bilgiler sisteme kabul edilmemelidir.
- Yeni oluşturulan başvurunun başlangıç durumu Taslak olmalıdır.
- Başvuru, ilgili öğrenci ve staj ilanı ile ilişkilendirilmelidir.

## 4. Öğrencinin Başvuru Yapması Kabul Kriterleri

**İlgili Jira Görevi:** SSTP-27 – Öğrencinin staj ilanına başvurması

- Öğrenci, başvuruya açık staj ilanlarına başvurabilmelidir.
- Başvuru işlemi için gerekli alanlar eksiksiz doldurulmalıdır.
- Aynı aktif dönem içerisinde aynı ilana birden fazla aktif başvuru yapılması engellenmelidir.
- Başvuru ilk oluşturulduğunda Taslak, değerlendirmeye gönderildiğinde Beklemede olarak kaydedilmelidir.
- Öğrenci yalnızca kendi başvurularına erişebilmelidir.

## 5. Firmanın Başvuruları Görüntülemesi Kabul Kriterleri

**İlgili Jira Görevi:** SSTP-28 – Firmanın başvuruyu görüntülemesi

- Firma yetkilisi kendi firmasına ait ilanlara yapılan başvuruları görüntüleyebilmelidir.
- Başvuru detaylarında ilgili öğrencinin ve başvurduğu ilanın bilgileri yer almalıdır.
- Başka firmalara ait başvurular görüntülenememelidir.
- Yetkisi olmayan kullanıcılar başvuru detaylarına erişememelidir.

## 6. Firmanın Başvuruyu Onaylaması veya Reddetmesi Kabul Kriterleri

**İlgili Jira Görevi:** SSTP-29 – Firmanın başvuruyu onaylaması veya reddetmesi

- Yetkili firma kullanıcısı değerlendirmeye uygun başvuruyu onaylayabilmelidir.
- Yetkili firma kullanıcısı değerlendirmeye uygun başvuruyu reddedebilmelidir.
- Reddedilen başvurular için ret gerekçesi girilmelidir.
- Onay veya ret işlemi sonrasında başvuru durumu güncellenmelidir.
- Geçersiz durum geçişlerine izin verilmemelidir.
- Yetkisi olmayan kullanıcıların onay veya ret işlemi yapması engellenmelidir.

## 7. Akademik Danışman Onay ve Ret Kriterleri (SSTP-7)

- Akademik danışman yalnızca kendisine atanmış öğrencilerin başvurularını görüntüleyebilmelidir.
- Uygun başvuruyu onaylayabilmeli veya gerekçesini belirterek reddedebilmelidir.
- Ret gerekçesi kaydedilmeli, karar öğrenciye görüntülenebilmelidir.
- Yetkisi olmayan danışmanın işlemi engellenmelidir.

## 8. Öğrencinin Başvuru Sonucunu Görüntülemesi Kabul Kriterleri

**İlgili Jira Görevi:** SSTP-30 – Öğrencinin başvuru sonucunu görüntülemesi

- Öğrenci kendi başvurularının güncel durumunu görüntüleyebilmelidir.
- Başvurunun onaylanıp onaylanmadığı açıkça belirtilmelidir.
- Reddedilen başvurularda ret gerekçesi görüntülenebilmelidir.
- Öğrenci başka öğrencilere ait başvuru sonuçlarına erişememelidir.
- Başvuru durumu değiştiğinde güncel durum sistemde gösterilmelidir.

## 9. Süreç Testi Kabul Kriterleri

**İlgili Jira Görevi:** SSTP-31 – Tüm sürecin test edilmesi

- Başvuru formunun zorunlu alan kontrolleri test edilmelidir.
- Öğrencinin başvuru oluşturma işlemi kontrol edilmelidir.
- Aynı aktif dönemde aynı ilana tekrar başvuru yapılması senaryosu test edilmelidir.
- Firma yetkilisinin yalnızca kendi ilanlarına ait başvuruları görüntüleyebildiği doğrulanmalıdır.
- Onay ve ret işlemlerinin doğru çalıştığı kontrol edilmelidir.
- Ret gerekçesinin kaydedildiği ve görüntülenebildiği doğrulanmalıdır.
- Öğrencinin yalnızca kendi başvuru sonuçlarını görüntüleyebildiği kontrol edilmelidir.
- Yetkisiz erişim ve geçersiz durum geçişi senaryoları test edilmelidir.

## 10. Genel Kabul Koşulları

Sprint 2 kapsamındaki başvuru ve onay sürecinin kabul edilebilmesi için:

1. Öğrenci başvuru işlemini gerekli koşulları sağlayarak gerçekleştirebilmelidir.
2. Başvurular doğru öğrenci ve ilan ile ilişkilendirilmelidir.
3. Firma yetkilileri yalnızca yetkili oldukları başvurular üzerinde işlem yapabilmelidir.
4. Onay ve ret işlemleri doğru şekilde kaydedilmelidir.
5. Ret gerekçeleri sistemde saklanmalıdır.
6. Öğrenciler başvuru sonuçlarını görüntüleyebilmelidir.
7. Yetkisiz erişim ve geçersiz işlemler engellenmelidir.

## 11. Sonuç

Bu dokümanda belirtilen kabul kriterleri, Sprint 2 kapsamında geliştirilecek başvuru ve onay sürecinin beklenen davranışlarını tanımlamaktadır.

Kriterleri, ders kapsamında hazırladığımız varsayımsal proje ve örnek test senaryoları için referans olarak kullanıyoruz. Kabul kriterlerinin tanımlanması, gerçek bir uygulamanın geliştirilmiş veya test edilmiş olduğu anlamına gelmez.
