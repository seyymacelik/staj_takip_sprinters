# Sprint 1 – Kabul Kriterleri

## Proje Bilgileri

- Proje: Staj Takip Platformu
- Ekip: SPRINTERS
- Sprint: 1
- Product Owner: Ceyda Tatar
- Jira Epic: SSTP-3
- Jira Görevi: SSTP-24
- Sprint Tarihleri: 28.10.2026 – 10.11.2026

## 1. Amaç

Bu dokümanın amacı, Staj Takip Platformu'nun Sprint 1 kapsamında yer alan kullanıcı kayıt ve giriş, rol yönetimi, yetkilendirme, şirket kaydı ve staj ilanı işlemlerinin kabul koşullarını tanımlamaktır.

## 2. Kullanıcı Kayıt ve Giriş İşlemleri (SSTP-18)

- Kullanıcı gerekli kayıt bilgilerini girebilmelidir.
- Eksik veya geçersiz bilgilerle kayıt oluşturulmamalıdır.
- Kayıtlı kullanıcı doğru e-posta ve şifre ile giriş yapabilmelidir.
- Yanlış şifre girildiğinde sisteme giriş engellenmelidir.
- Kullanıcıya hatalı giriş durumunda uygun bilgilendirme mesajı gösterilmelidir.

## 3. Kullanıcı Rollerinin Tanımlanması (SSTP-19)

- Sistem öğrenci, akademik danışman, şirket yetkilisi ve koordinatör rollerini desteklemelidir.
- Her kullanıcıya uygun bir rol atanabilmelidir.
- Kullanıcı rol bilgisi sistemde saklanmalıdır.
- Yetkisiz veya tanımlanmamış roller kabul edilmemelidir.

## 4. Rol Bazlı Yetkilendirme (SSTP-20)

- Kullanıcı yalnızca kendi rolüne tanımlanan işlemleri gerçekleştirebilmelidir.
- Öğrenci, şirket yönetimi işlemlerine erişememelidir.
- Şirket yetkilisi kendi şirketine ait ilanları yönetebilmelidir.
- Koordinatör ilan onaylama işlemini gerçekleştirebilmelidir.
- Yetkisiz erişim girişimleri engellenmelidir.

## 5. Staj İlanı Oluşturma ve Düzenleme (SSTP-21)

- Şirket yetkilisi staj ilanı oluşturabilmelidir.
- İlan için gerekli bilgiler girilmelidir.
- Eksik bilgilerle ilan oluşturulmamalıdır.
- Şirket yetkilisi kendi ilan bilgilerini düzenleyebilmelidir.
- Geçmiş tarihli staj ilanı oluşturulması engellenmelidir.

## 6. Staj İlanlarının Listelenmesi ve Görüntülenmesi (SSTP-22)

- Öğrenciler yayınlanmış ilanları görüntüleyebilmelidir.
- İlan detayları doğru ve eksiksiz gösterilmelidir.
- Onaylanmamış ilanlar öğrencilere açık ilan olarak gösterilmemelidir.
- İlanlar belirlenen kriterlere göre filtrelenebilmelidir.

## 7. Staj İlanı Silme ve Yönetim Testleri (SSTP-23)

- Yetkili şirket kullanıcısı kendi ilanını silebilmelidir.
- Yetkisiz kullanıcılar ilan silme işlemi yapamamalıdır.
- Silinen ilan aktif ilan listesinde görüntülenmemelidir.
- İlan silme işlemi sonrasında sistem tutarlı durumda kalmalıdır.

## 8. Hata Senaryoları

| Jira ID | Hata Senaryosu | Kabul Koşulu |
|---|---|---|
| SSTP-45 | Geçersiz şifre ile sisteme giriş yapılabilmesi | Geçersiz şifreyle giriş engellenmelidir. |
| SSTP-46 | Öğrencinin firma yetkilerine erişebilmesi | Öğrencinin firma yetkilerine erişimi engellenmelidir. |
| SSTP-47 | Geçmiş tarihli staj ilanı oluşturulabilmesi | Geçmiş tarihli ilan oluşturulması engellenmelidir. |

## 9. Genel Kabul Koşulları

Sprint 1 kapsamındaki çalışmaların kabul edilebilmesi için:

1. Kullanıcı kayıt ve giriş işlemleri tanımlanan koşulları karşılamalıdır.
2. Kullanıcı rolleri doğru şekilde tanımlanmalıdır.
3. Rol bazlı erişim kontrolleri uygulanmalıdır.
4. Şirket ve staj ilanı yönetimi işlemleri beklenen şekilde çalışmalıdır.
5. İlan listeleme ve filtreleme işlemleri doğru sonuç vermelidir.
6. Belirlenen hata senaryoları test edilmeli ve hatalı işlemler engellenmelidir.

## 10. Beklenen Sonuç

Sprint 1 sonunda kullanıcı, rol ve ilan yönetimi modüllerinin belirlenen kabul kriterlerini karşılaması hedeflenmektedir. Bu kriterler geliştirme ve test çalışmalarında referans olarak kullanılacaktır.

**Not:** Bu doküman kabul koşullarını tanımlar. Maddelerin tamamlanmış veya testlerden geçmiş olduğunu tek başına göstermez.
