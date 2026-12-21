# Katkı Rehberi (`CONTRIBUTING.md`)

`sct-mun-mit-delegation` reposuna katkı sağlamak, içeriği geliştirmek veya kendi delegasyonunuza uyarlamak için bu rehberi izleyebilirsiniz.

## Temel Katkı İlkeleri

1. **Kaynak Disiplini:** Kaynağı doğrulanmamış sayısal istatistik, yüzde veya anket verisi **eklemeyin**. Resmi uluslararası belgeler (`UNCRC`, Güvenli Okullar Bildirgesi, UNESCO/UNICEF standartları vb.) ve ilkesel argümanlarla ilerleyin.
2. **Diplomatik Dil:** Konuşma metinlerinde ve örnek notlarda SÇT MUN kuralı gereği `"biz / siz"` dilini koruyun (`"ben / sen"` kullanmayın).
3. **Kodlama Standartı:** Tüm metin dosyaları **BOM'suz UTF-8** olmalıdır.
4. **Çevrimdışı Önceliği:** `index.html`, `sct_mun_mit_hazirlik.html` ve `assets/*.svg` dosyalarına harici CDN bağımlılığı eklemeyin.

## Geliştirme Akışı

1. Depoyu fork edin ve yeni bir dal açın:
   ```bash
   git checkout -b feat/yeni-gelistirme
   ```
2. Değişikliklerinizi yapın (örneğin `docs/`, `assets/` veya `README.md`).
3. Pull Request göndermeden önce otomatik doğrulayıcıyı çalıştırın:
   ```bash
   python scripts/validate_repo.py
   ```
4. Değişikliğinizi özetleyen açık bir commit mesajı ve Pull Request açıklaması ekleyin.

## İlgili Belgeler

- [Ana El Kitabı (`README.md`)](./README.md)
- [Değişiklik Günlüğü (`CHANGELOG.md`)](./CHANGELOG.md)
- [Lisans (`LICENSE`)](./LICENSE)
