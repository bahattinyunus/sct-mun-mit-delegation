# Değişiklik Günlüğü (`CHANGELOG.md`)

Bu projedeki önemli değişiklikler kronolojik olarak burada belgelenir.

## [v3.0.0] — 2026-12-21
### Eklendi
- **Canlı Komite Komuta Merkezi (`index.html`):** GitHub Pages hazır, %100 çevrimdışı çalışan, koyu/açık tema destekli 5 sekmeli web uygulaması (Kürsü Zamanlayıcısı & Konuşma Koçu, Canlı Blok Takipçisi, Diplomatik Not Üreticisi, Etkileşimli Karar Taslağı Oluşturucu, Anlık Arama).
- **Modüler Dokümantasyon Seti (`docs/`):**
  - `docs/position-paper.md` (Resmi Pozisyon Belgesi)
  - `docs/draft-resolution.md` (`(a)/(b)/(c)` alt maddeli Tam Karar Taslağı 1.1)
  - `docs/speech-bank.md` (17 metinlik kapsamlı konuşma bankası)
  - `docs/crisis-and-lobbying-playbook.md` (Lobi, bloklaşma ve kriz yönetimi el kitabı)
  - `docs/rules-of-procedure.md` (Usul kuralları, oylama ve 25+ terimli TR–EN sözlük)
- **Yeni Vektörel Görseller:** `assets/hero-banner.svg` ve `assets/privacy-first-architecture.svg`.
- **Otomasyon ve Açık Kaynak Altyapısı:** `scripts/validate_repo.py`, `.github/workflows/validate.yml`, Issue ve PR şablonları, `CONTRIBUTING.md`, `CHANGELOG.md`, `.gitignore`.

### Değiştirildi
- `README.md` hero banner, CI rozeti, modüler dokümantasyon vitrini ve teknik mimari diyagramıyla güncellendi.
- `sct_mun_mit_hazirlik.html` üst menüsüne `index.html` bağlantısı ve `privacy-first-architecture.svg` bölüm kartı eklendi.

## [v2.0.0] — 2026-12-21
### Eklendi
- `sct_mun_mit_hazirlik.html` çevrimdışı A4 PDF yazdırılabilir delege dosyası.
- `assets/mit_mun_zihin_haritasi.svg` vektörel zihin haritası.
- `LICENSE` (MIT License).

### Değiştirildi
- `README.md` UTF-16 LE formatından BOM'suz UTF-8 formatına dönüştürüldü ve 14 bölümlü, 4 Mermaid diyagramlı kapsamlı el kitabına genişletildi.

## [v1.0.0] — 2026-12-21
### Eklendi
- İlk depo kurulumu (`first commit`) ve temel MIT delegasyon notları.
