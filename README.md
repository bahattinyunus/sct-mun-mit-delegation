<div align="center">

![MIT Delegasyonu — SÇT MUN 2026 Hero Banner](./assets/hero-banner.svg)

# 🛡️ sct-mun-mit-delegation

> *“İnsan bu dünyaya ilim ve dua vasıtasıyla tekemmül etmek için gelmiştir.”*  
> — **Bediüzzaman Said Nursî**

**SÇT MUN 2026 — Massachusetts Institute of Technology (MIT) Delegasyonu Kapsamlı Hazırlık, Canlı Komuta Merkezi ve Diplomasi El Kitabı**

![CI](https://github.com/bahattinyunus/sct-mun-mit-delegation/actions/workflows/validate.yml/badge.svg)
![SÇT MUN 2026](https://img.shields.io/badge/Etkinlik-S%C3%87T%20MUN%202026-0B3C5D?style=for-the-badge)
![MIT Delegasyonu](https://img.shields.io/badge/Delegasyon-MIT-A31F34?style=for-the-badge)
![Tarih](https://img.shields.io/badge/Tarih-21%20Aral%C4%B1k%202026-1D6F42?style=for-the-badge)
![GitHub Pages](https://img.shields.io/badge/Web-GitHub%20Pages%20Haz%C4%B1r-0B3C5D?style=for-the-badge)
![Çevrimdışı HTML](https://img.shields.io/badge/%C3%87evrimd%C4%B1%C5%9F%C4%B1-HTML%20%2F%20A4%20PDF-B45309?style=for-the-badge)
![MIT License](https://img.shields.io/badge/Lisans-MIT%20License-0066CC?style=for-the-badge)

**Hızlı Erişim:** [🎛️ Canlı Komuta Merkezi (`index.html`)](./index.html) • [🖨️ A4 PDF Delege Dosyası (`sct_mun_mit_hazirlik.html`)](./sct_mun_mit_hazirlik.html) • [🗺️ Zihin Haritası](./assets/mit_mun_zihin_haritasi.svg) • [🏗️ Teknik Mimari](./assets/privacy-first-architecture.svg) • [📜 Lisans](./LICENSE)

</div>

---

> *“Güvenlik ile özgürlük arasında bilimsel bir denge kurmak hepimizin sorumluluğudur.”*  
> — **Massachusetts Institute of Technology (MIT) Delegasyonu**

Bu repository (`sct-mun-mit-delegation`), **21 Aralık 2026** tarihinde **Tunçalp Kongre Merkezi / Hacettepe Üniversitesi** ev sahipliğinde düzenlenen **SÇT MUN 2026** konferansında **MIT (Massachusetts Institute of Technology)** delegasyonunun tüm stratejik hazırlıklarını, uluslararası hukuk dayanaklarını, kürsü konuşma metinlerini, hafıza kartlarını, kriz senaryolarını, 10 maddelik karar taslağı paketini, usul komutlarını, MUN terimler sözlüğünü, diplomatik not şablonlarını ve görsel zihin haritalarını tek bir çatı altında toplamak amacıyla hazırlanmıştır.

**Yönetici Özeti:** MIT delegasyonu komitede **gözetim yerine mahremiyeti**, **tepkisellik yerine kanıt temelli erken uyarıyı**, **kapalı lisanslı tekeller yerine açık kaynak (`open-source`) eşitliğini** ve **salt cezalandırma yerine öğretmen–psikososyal destek merkezli insan odaklı müdahaleyi** savunur. Bu depo hem dijital araştırma için `README.md` ana kılavuzunu ve `docs/` modüler belgelerini, hem canlı oturumda kullanabileceğiniz [`index.html`](./index.html) komuta merkezini, hem de internet olmadan A4 PDF olarak yazdırılabilecek [`sct_mun_mit_hazirlik.html`](./sct_mun_mit_hazirlik.html) delege dosyasını içerir.

### 🎛️ Canlı Komuta Merkezi & Modüler Dokümantasyon Vitrini

| Modül | Dosya | Öne Çıkan Özellikler |
| :--- | :--- | :--- |
| **Canlı Komite Komuta Merkezi** | [`index.html`](./index.html) | GitHub Pages hazır, %100 çevrimdışı, koyu/açık tema: Kürsü zamanlayıcısı + konuşma koçu, canlı blok takipçisi, not üretici, interaktif taslak oluşturucu, anlık arama. |
| **A4 PDF Delege Dosyası** | [`sct_mun_mit_hazirlik.html`](./sct_mun_mit_hazirlik.html) | `@media print` A4 düzeni, gömülü vektörel şemalar, `localStorage` destekli operatif madde takip ve kontrol listesi. |
| **Resmi Pozisyon Belgesi** | [`docs/position-paper.md`](./docs/position-paper.md) | 5 bölümlü resmi MUN pozisyon belgesi, uluslararası hukuk dayanakları ve kaynakça. |
| **Tam Karar Taslağı 1.1** | [`docs/draft-resolution.md`](./docs/draft-resolution.md) | 8 giriş maddesi + `(a)/(b)/(c)` alt maddeli 10 operatif madde, Sponsor/Signatory tablosu ve değişiklik kılavuzu. |
| **Konuşma Bankası (17 Metin)** | [`docs/speech-bank.md`](./docs/speech-bank.md) | Açılış, GSL, 7 modere, 4 kriz, 2 değişiklik savunma, sponsor sunuşu ve kapanış + hafıza kartları. |
| **Lobi & Kriz El Kitabı** | [`docs/crisis-and-lobbying-playbook.md`](./docs/crisis-and-lobbying-playbook.md) | 15 dk serbest müzakere taktiği, 6 delegasyon arketipi, 4 kriz aksiyon kartı, 9 savunma, 10 POI. |
| **Usul & Oylama Rehberi** | [`docs/rules-of-procedure.md`](./docs/rules-of-procedure.md) | Önerge öncelik merdiveni, yeter sayı/çoğunluk, yoklamalı oylama, madde bölme ve 26 terimli sözlük. |
| **Katkı & Sürüm Yönetimi** | [`CONTRIBUTING.md`](./CONTRIBUTING.md) • [`CHANGELOG.md`](./CHANGELOG.md) | Açık kaynak katkı kuralları, şablonlar ve sürüm tarihçesi (`v1.0.0` → `v3.0.0`). |
| **Otomatik Doğrulayıcı & CI** | [`scripts/validate_repo.py`](./scripts/validate_repo.py) | UTF-8, SVG XML, iç/göreli link, kod çiti, HTML denge ve çevrimdışı garantisi kontrolleri (GitHub Actions). |

---

## 📑 İçindekiler

- [📌 Konferans, Komite ve Gündem Bilgileri](#konferans-bilgileri)
- [🌍 Uluslararası Hukuk, Sözleşmeler ve Referans Çerçevesi](#uluslararasi-cerceve)
- [📂 Repo Mimarisi ve Görsel Strateji Haritaları](#repo-mimarisi)
- [💡 MIT Delegasyonunun Felsefesi, Kırmızı Çizgileri ve Stratejik Alıntılar](#felsefe-ve-alintilar)
- [🧠 Üç Temel Politika Sütunu ve Teknik Yönetişim Mimarisi](#politika-sutunlari)
- [🎤 Kürsü Konuşma Metinleri, Modere Oturum Kütüphanesi ve Hafıza Kartları](#konusma-metinleri)
- [🤝 Bloklaşma, Müttefiklik ve Paydaş Stratejisi](#bloklasma-stratejisi)
- [🛡️ Olası İtirazlar, Savunma Matrisi ve POI Bankası](#itiraz-savunma-matrisi)
- [🚨 Kriz Senaryoları ve Acil Komite Müdahale Rehberi](#kriz-senaryolari)
- [📜 Tam Karar Taslağı (Draft Resolution) Paketi ve Değişiklik Stratejisi](#karar-taslagi)
- [⚡ Hızlı Usul, Önerge ve Komut Rehberi](#usul-rehberi)
- [📖 MUN Diplomatik Terimler Sözlüğü (Türkçe – İngilizce)](#terimler-sozlugu)
- [✉️ Diplomatik Not Şablonları, Oturum Planı ve Kontrol Listesi](#not-ve-kontrol-listesi)
- [🚀 Katkı, Çevrimdışı PDF Kullanımı ve Lisans](#katki-ve-lisans)

---

<a id="konferans-bilgileri"></a>
## 📌 Konferans, Komite ve Gündem Bilgileri

| Başlık | Detay |
| :--- | :--- |
| **Repo Adı** | `sct-mun-mit-delegation` |
| **Etkinlik** | SÇT MUN 2026 |
| **Tarih / Saat** | 21 Aralık 2026 / 10.00 – 17.30 |
| **Konum** | Tunçalp Kongre Merkezi / Hacettepe Üniversitesi |
| **Temsil Edilen Kurum** | Massachusetts Institute of Technology (MIT) |
| **Gündem Maddesi** | Okullarda Şiddet, Suç ve Güvenlik Krizleri: Eğitim Ortamlarının Korunması İçin Uluslararası Yönerge Hazırlanması |
| **Komite Çalışma Dili** | Türkçe (`"biz / siz"` diplomatik hitabı) |
| **Hedef Çıktı** | Uluslararası Güvenli Okul Yönergesi / Karar Taslağı (`Draft Resolution`) |
| **Kıyafet Kuralı** | Business Formal (Resmi İş Kıyafeti) |
| **Çevrimdışı Delege Dosyası** | [`sct_mun_mit_hazirlik.html`](./sct_mun_mit_hazirlik.html) (A4 PDF yazdırılabilir) |

### Gündem Çerçevesi: Sorunun Dört Temel Boyutu

Okullarda ve kampüslerde yaşanan güvenlik krizleri yalnızca polis/güvenlik tedbirleri veya disiplin cezalarıyla çözülebilecek tek boyutlu sorunlar değildir. MIT delegasyonu gündemi birbirini doğrudan tetikleyen **dört temel boyut** üzerinden analiz eder:

1. **Fiziksel Şiddet ve Kampüs Riskleri:** Olay gerçekleştikten sonra devreye giren tepkisel ve salt cezalandırıcı yaklaşımlar, tekrar eden şiddet döngüsünü kırmakta yetersiz kalmaktadır. Eğitim kurumlarının risk sinyallerini erken aşamada fark edebilen bilimsel, şeffaf ve önleyici protokollere ihtiyacı vardır.
2. **Siber Zorbalık ve Dijital Manipülasyon:** Çevrim içi nefret söylemi, kimlik taklidi, oltalama, kişisel veri ifşası ve hedef gösterme gibi dijital tehditler; okul iklimini zayıflatmakta ve pek çok durumda fiziksel çatışma ile şiddeti doğrudan tetikleyen bir unsura dönüşmektedir.
3. **Kurumsal Kriz Hazırlıksızlığı:** Pek çok okul hem etik erken uyarı altyapısından hem düzenli kriz yönetimi simülasyonlarından hem de yeterli rehberlik ve psikososyal destek kapasitesinden yoksundur.
4. **Teknolojik ve Ekonomik Erişim Eşitsizliği:** Güvenlik araçlarının yüksek lisans ücretli ve kapalı kaynaklı ürünlere hapsedilmesi, yalnızca yüksek bütçeli kurumların korunabildiği eşitsiz bir küresel tablo yaratmaktadır.

### MIT Kurumsal Profili ve Komitedeki Rolü

- **Bilimsel ve Kanıt Temelli Yaklaşım:** Önerilerimiz ideolojik varsayımlara değil; veri bilimi, insan odaklı tasarım, siber güvenlik mühendisliği ve eğitim bilimlerinin kesişimindeki kanıt temelli ilkelere dayanır.
- **Açık Erişim ve Açık Bilim Mirası:** MIT OpenCourseWare (`OCW`) ve açık kaynak araştırma geleneğiyle uyumlu olarak; geliştirilen güvenli okul yönergelerinin, risk analizi araçlarının ve kriz simülasyonu kılavuzlarının ücretsiz, şeffaf ve yerelleştirilebilir biçimde paylaşılmasını savunuruz.
- **İnsan Odaklı Etik Teknoloji:** Teknoloji hiçbir zaman öğretmenin, rehberlik uzmanının veya öğrenci mahremiyetinin yerine ikame edilemez. MIT komitede; teknoloji yanlıları ile veri gizliliği savunucuları arasında **yapıcı bir bilimsel köprü** rolü üstlenir.

> [!NOTE]
> **Kaynak Disiplini İlkesi:** Bu rehberde kaynağı doğrulanmamış hiçbir sayısal istatistik, anket oranı veya yüzdeye yer verilmemiştir. Kürsü konuşmalarında, bilgi taleplerinde (`POI`) ve karar taslağı yazımında yalnızca doğrulanabilir resmi uluslararası belgeler (BM, UNESCO, UNICEF vb.) ve ilkesel bilimsel argümanlar kullanılmalıdır.

---

<a id="uluslararasi-cerceve"></a>
## 🌍 Uluslararası Hukuk, Sözleşmeler ve Referans Çerçevesi

Karar taslağında ve kürsüde argümanlarımızı sağlam temellere oturtmak için kullanılabilecek temel uluslararası belgeler ve ilkeler:

| Uluslararası Belge / İlke | Kapsam ve Temel Vurgu | MIT Politikasıyla Bağlantısı |
| :--- | :--- | :--- |
| **BM Çocuk Haklarına Dair Sözleşme (`UNCRC`)** | Her çocuğun şiddetten, istismardan ve ihmalden uzak, güvenli ve saygın bir eğitim ortamında öğrenim görme hakkını ve mahremiyetini güvence altına alır. | Eğitim ortamlarını korku ve fişlemeye dayalı gözetimden uzak tutarak koruma yaklaşımımızın temel hukuki dayanağıdır. |
| **Güvenli Okullar Bildirgesi (`Safe Schools Declaration`)** | Eğitim kurumlarının şiddet ve çatışmadan korunması için devletlerin önleyici taahhütler almasını ve kesintisiz güvenli eğitimi teşvik eder. | Uluslararası yönergede gönüllü katılım ve önleyici kurumsal kapasite inşasının referans çerçevesidir. |
| **UNESCO Yapay Zekâ Etiği Tavsiye Kararı (2021)** | Yapay zekâ sistemlerinde şeffaflık, hesap verebilirlik, insan gözetimi, ayrımcılık karşıtlığı ve veri mahremiyetini küresel standart olarak tanımlar. | *Etik Yapay Zekâ ve Mahremiyet Standardı* maddemizin ve bağımsız akademik denetim önerimizin doğrudan temelidir. |
| **UNESCO / UNICEF Güvenli Öğrenme Ortamları Yaklaşımı** | Okul içi şiddet ve zorbalıkla mücadelede önleyici eğitim, güvenli bildirim mekanizmaları ve psikososyal desteği birlikte ele alır. | Teknolojiyi öğretmen ve rehberlik merkezli müdahale zincirine bağlayan insan odaklı modelimizi destekler. |
| **BM Sürdürülebilir Kalkınma Amaçları (`SKA 4` & `SKA 16`)** | `SKA 4` kapsayıcı ve güvenli nitelikli eğitimi; `SKA 16` ise şiddetin azaltılmasını ve hesap verebilir, kapsayıcı kurumları hedefler. | Açık kaynaklı araçlarla düşük bütçeli ve kırsal okulların güvenli eğitime eşit erişimini gerekçelendirir. |
| **Tasarımda Mahremiyet (`Privacy by Design`) İlkesi** | Veri koruma ve kimliksizleştirmenin sonradan yama olarak değil, sistemin mimari çekirdeğinde en baştan kurulmasını öngörür. | Anonimleştirilmiş erken uyarı platformumuzun ve yüz tanıma yasağımızın teknik tasarım ölçütüdür. |

> [!TIP]
> **Kürsüde Atıf Tekniği:** *“BM Çocuk Haklarına Dair Sözleşme ve UNESCO’nun 2021 tarihli Yapay Zekâ Etiği Tavsiye Kararı ışığında bizler, öğrenci mahremiyetini zedelemeyen şeffaf erken uyarı standartlarını savunuyoruz.”*

---

<a id="repo-mimarisi"></a>
## 📂 Repo Mimarisi ve Görsel Strateji Haritaları

```text
sct-mun-mit-delegation/
├── README.md                                  # Kapsamlı ana strateji, diplomasi ve rehber el kitabı
├── index.html                                 # GitHub Pages hazır, çevrimdışı Canlı Komite Komuta Merkezi (5 sekme)
├── sct_mun_mit_hazirlik.html                  # Çevrimdışı çalışan, A4 PDF yazdırılabilir interaktif delege dosyası
├── CONTRIBUTING.md                            # Açık kaynak katkı ve uyarlama rehberi
├── CHANGELOG.md                               # Sürüm tarihçesi (v1.0.0 → v3.0.0)
├── LICENSE                                    # MIT License (Açık kaynak paylaşım lisansı)
├── .gitignore                                 # Git yoksayma kuralları
├── assets/
│   ├── hero-banner.svg                        # GitHub README üst kapak afişi
│   ├── mit_mun_zihin_haritasi.svg             # Yüksek çözünürlüklü vektörel strateji zihin haritası
│   └── privacy-first-architecture.svg         # 4 katmanlı Privacy-First teknik mimari diyagramı
├── docs/
│   ├── position-paper.md                      # Resmi MUN Pozisyon Belgesi
│   ├── draft-resolution.md                    # (a)/(b)/(c) alt maddeli Tam Karar Taslağı 1.1
│   ├── speech-bank.md                         # 17 metinlik kapsamlı konuşma bankası
│   ├── crisis-and-lobbying-playbook.md        # Lobi, bloklaşma ve kriz yönetimi el kitabı
│   └── rules-of-procedure.md                  # Usul kuralları, oylama ve 26 terimli sözlük
├── scripts/
│   └── validate_repo.py                       # UTF-8, SVG XML, link ve HTML doğrulayıcı
└── .github/
    ├── workflows/validate.yml                 # GitHub Actions otomatik doğrulama ve JS sözdizimi CI
    ├── ISSUE_TEMPLATE/
    │   ├── policy-proposal.md                 # Politika önerisi issue şablonu
    │   └── delegation-adaptation.md           # Delegasyon uyarlama issue şablonu
    └── PULL_REQUEST_TEMPLATE.md               # Pull Request kontrol listesi şablonu
```

| Dosya | Format | Kullanım Amacı |
| :--- | :--- | :--- |
| [`index.html`](./index.html) | HTML5 / CSS3 / JS | Canlı komite oturumunda kullanılan 5 sekmeli çevrimdışı komuta merkezi (zamanlayıcı, blok, not, taslak, arama). |
| [`sct_mun_mit_hazirlik.html`](./sct_mun_mit_hazirlik.html) | HTML5 / CSS3 / JS | İnternet olmadan açılabilen, etkileşimli kontrol listesi ve tek tıkla A4 PDF yazdırma özelliği olan delege dosyası. |
| [`README.md`](./README.md) | Markdown (`UTF-8`) | GitHub üzerinden okunabilir tam kapsamlı araştırma, konuşma, karar taslağı ve usul el kitabı. |
| [`assets/hero-banner.svg`](./assets/hero-banner.svg) | Vektörel SVG | Üst başlık kapak afişi ve özet metrik kartları. |
| [`assets/mit_mun_zihin_haritasi.svg`](./assets/mit_mun_zihin_haritasi.svg) | Vektörel SVG | 3 politika sütununu ve komite diplomasi akışını özetleyen zihin haritası. |
| [`assets/privacy-first-architecture.svg`](./assets/privacy-first-architecture.svg) | Vektörel SVG | Kimliksizleştirme sınırı, insan onayı kapısı, hibrit yol ve kırmızı çizgileri gösteren teknik mimari. |
| [`docs/`](./docs/position-paper.md) | Markdown (`5` belge) | Pozisyon belgesi, tam karar taslağı, konuşma bankası, kriz playbook'u ve usul kuralları. |
| [`scripts/validate_repo.py`](./scripts/validate_repo.py) | Python 3 | Kodlama, SVG XML, link, kod çiti, HTML denge ve çevrimdışı uyumluluk doğrulayıcısı. |
| [`CONTRIBUTING.md`](./CONTRIBUTING.md) • [`CHANGELOG.md`](./CHANGELOG.md) | Markdown (`UTF-8`) | Katkı ilkeleri ve sürüm günlüğü. |
| [`LICENSE`](./LICENSE) | Metin (`MIT`) | Depodaki şablon ve hazırlık materyallerinin açık kaynak paylaşım ve uyarlama koşulları. |

### Vektörel Strateji Zihin Haritası

![MIT Delegasyonu — SÇT MUN 2026 Stratejik Zihin Haritası](./assets/mit_mun_zihin_haritasi.svg)

---

### Diyagram 1: MIT Politika ve Çözüm Mimarisi

```mermaid
flowchart TD
    A["MIT Ana Felsefesi: Güvenlik + Özgürlük (Bilimsel Denge)"] --> B["1. Etik Teknoloji ve Erken Uyarı"]
    A --> C["2. Siber Güvenlik ve Dijital Okuryazarlık"]
    A --> D["3. Bilimsel İş Birliği ve Açık Erişim"]

    B --> B1["Anonimleştirilmiş Veri Analizi"]
    B --> B2["Privacy-First Tasarım & Yüz Tanıma Yasağı"]
    C --> C1["Teknik Güvenlik & Olay Müdahale"]
    C --> C2["Uygulamalı Müfredat & Güvenli Bildirim"]
    D --> D1["Açık Kaynaklı Araçlar (Open-Source)"]
    D --> D2["Üniversite–Okul Kriz Simülasyonları & Hibrit Modül"]

    B1 --> E["İnsan Odaklı Müdahale: Öğretmenler + Psikososyal Destek"]
    B2 --> E
    C1 --> E
    C2 --> E
    D1 --> E
    D2 --> E

    E --> F["Koruma Kalkanları: Bağımsız Akademik Denetim & Yıllık Etki Raporu"]
```

### Diyagram 2: SÇT MUN Komite Akışı ve MIT Eylem Haritası

```mermaid
flowchart LR
    S1["Yoklama: Mevcut"] --> S2["Açılış (60 sn) & GSL (90 sn)"]
    S2 --> S3["Modere Oturumlar (Alt Konular)"]
    S3 --> S4["Serbest Müzakere & Bloklaşma"]
    S4 --> S5["Ortak Çalışma Kâğıdı"]
    S5 --> S6["Karar Taslağı & Değişiklikler"]
    S6 --> S7["Savunma, Kapanış & Oylama"]
```

### Diyagram 3: `Privacy-First` Etik Erken Uyarı Veri Akış Mimarisi

```mermaid
flowchart TD
    I1["Anonim Okul İklimi Geri Bildirimi & Risk Sinyalleri"] --> G1["Kimliksizleştirme Katmanı (Kişisel Veri Ayrıştırılır)"]
    G1 --> G2["Algoritmik Önyargı ve Etik Filtresi"]
    G2 --> G3["İnsan Onayı Kapısı (Eğitimli Öğretmen / Rehberlik Uzmanı)"]
    G3 -->|"Risk Doğrulandı"| O1["Psikososyal Destek & Önleyici Yönlendirme"]
    G3 -->|"Yanlış Alarm / Yetersiz Veri"| O2["Sürecin Durdurulması & Model İyileştirme"]
    O1 --> A1["Bağımsız Akademik Denetim & Yıllık Şeffaflık Raporu"]
    O2 --> A1
```

### Diyagram 4: Müzakere, Değişiklik Önergesi ve Karar Taslağı Onay Akışı

```mermaid
flowchart LR
    W1["MIT Çekirdek Maddeleri"] --> W2["Müttefik Blok Görüşmesi"]
    W2 --> W3["Ortak Çalışma Kâğıdı"]
    W3 --> W4["Sponsor & İmza Sahipleri"]
    W4 --> W5["Resmi Karar Taslağı"]
    W5 -->|"Dostane Değişiklik"| W6["Konsensüs Güncellemesi"]
    W5 -->|"Dostane Olmayan Değişiklik"| W7["Komite Oylaması"]
    W6 --> W8["Nihai Oylama & Kabul"]
    W7 --> W8
```

---

<a id="felsefe-ve-alintilar"></a>
## 💡 MIT Delegasyonunun Felsefesi, Kırmızı Çizgileri ve Stratejik Alıntılar

Komite boyunca **kanıt temelli politika üretimi**, **etik yapay zeka**, **öğrenci mahremiyeti** ve **açık erişim (`open-source`)** ilkeleri savunulacaktır.

### Temel Stratejik Alıntılar

> “Eğitim kurumları, yalnızca bilginin aktarıldığı binalar değil; insanlığın geleceğini şekillendiren güvenli ekosistemlerdir.”

> “Teknoloji öğrenciyi izlemek veya fişlemek için değil; mahremiyeti koruyan şeffaf bir erken uyarı kalkanı oluşturmak için kullanılmalıdır.”

> “Kriz yaşandıktan sonra devreye giren cezalandırıcı tepkiler önleyici değildir; asıl çözüm, risk sinyallerini etik veri bilimiyle erken aşamada yakalamaktır.”

> “Güvenlik teknolojileri yalnızca yüksek bütçeli kurumların ayrıcalığı olmamalı; açık kaynaklı modellerle tüm dünyadaki okullara eşit biçimde ulaştırılmalıdır.”

> “Algoritmalar yalnızca erken sinyal üretir; müdahalenin merkezinde her zaman eğitimli öğretmenler ve psikososyal destek birimleri yer almalıdır.”

### Ek Diplomatik Alıntılar ve Kapanış Cümleleri

> “Güven iklimini yok eden bir güvenlik sistemi, korumaya çalıştığı eğitimin ruhunu içeriden aşındırır.”

> “Açık kaynak kod, yalnızca bütçe tasarrufu değildir; aynı zamanda ayrımcılığa ve gizli gözetime karşı en güçlü bilimsel denetim aracıdır.”

> “Çevrim içi zorbalığı okul duvarlarının dışında sanmak, fırtınayı camdan izleyip çatıyı güçlendirmemeye benzer.”

> “Her öğrenci aynı donanıma sahip olmayabilir; ancak her öğrenci aynı güvenlik hakkına ve aynı saygınlığa sahiptir.”

> “Bizler korkuya dayalı değil, bilime, şeffaflığa ve insan onuruna dayalı bir uluslararası yönerge öneriyoruz.”

### Müzakere Pusulası: Kırmızı Çizgiler vs. Esneklik Alanları

| Eksen | 🔴 Kırmızı Çizgilerimiz (Kesinlikle Reddettiklerimiz) | 🟢 Esneklik Alanlarımız (Uzlaşabileceğimiz Noktalar) |
| :--- | :--- | :--- |
| **Gözetim & Mahremiyet** | Okullarda kitlesel biyometrik izleme, yüz tanıma ile öğrenci fişleme ve izinsiz veri toplama. | Ülkelerin kendi veri koruma mevzuatlarına uygun, yerel düzeyde barındırılan anonim veri mimarileri. |
| **Algoritmik Şeffaflık** | Kaynağı belirsiz, denetime kapalı “kara kutu” yapay zekâ ve otomatik disiplin/cezalandırma algoritmaları. | Bağımsız akademik kurulların ulusal veya bölgesel düzeyde kurulması ve raporlama takviminin esnetilmesi. |
| **Erişim & Lisanslama** | Okulları yüksek lisans ücretlerine bağımlı kılan kapalı kaynaklı ve tekelci güvenlik yazılımları. | Çekirdek modüllerin açık kaynak kalması şartıyla, yerel entegrasyon ve teknik bakım için kamu–üniversite–özel destek ortaklıkları. |
| **Müdahale Yaklaşımı** | Öğretmenleri, rehberlik servislerini ve psikososyal desteği dışlayan salt güvenlikçi / cezalandırıcı modeller. | Dijital altyapının yetersiz olduğu bölgelerde hibrit veya tamamen çevrimdışı kriz protokollerinin uygulanması. |
| **Katılım & Egemenlik** | Ülke mevzuatını yok sayan ve eğitim verilerinin zorunlu olarak tek bir merkezi havuza aktarılmasını dayatan yapılar. | Programlara gönüllü katılım, aşamalı pilot uygulamalar ve yerel ihtiyaçlara göre modül seçimi. |
| **Siber Güvenlik & Bildirim** | Şifrelemeyen, denetlenmeyen veya öğrencinin kimliğini açığa çıkararak misilleme riski doğuran ihbar araçları. | Dil, arayüz ve yönlendirme zincirinin okul kültürlerine göre yerelleştirilmesi; anonim ile isteğe bağlı iletişim seçenekleri. |

---

<a id="politika-sutunlari"></a>
## 🧠 Üç Temel Politika Sütunu ve Teknik Yönetişim Mimarisi

1. **Etik Teknoloji ve Erken Uyarı (`Privacy-First`):** Kişisel verileri ve öğrenci mahremiyetini ihlal etmeden, risk sinyallerini anonimleştirilmiş verilerle analiz eden, bağımsız akademik denetime açık erken uyarı modelleri geliştirmek.
2. **Siber Güvenlik ve Dijital Okuryazarlık:** Gençlerin çevrim içi zorbalık, oltalama, nefret söylemi ve manipülasyona karşı korunması için teknik güvenlik standartları ve uygulamalı eğitim modülleri oluşturmak.
3. **Bilimsel İş Birliği ve Açık Erişim (`Open-Source`):** Geliştirilen kampüs güvenliği yönergelerini ve kriz yönetimi simülasyonlarını, ekonomik imkânları sınırlı olan okullarla da ücretsiz ve açık kaynak olarak paylaşmak.

### Uygulama ve Denetim Matrisi

| Politika Sütunu | Temel Hedef | Somut Mekanizma | Etik Güvence (`Safeguard`) | İzleme / Başarı Ölçütü |
| :--- | :--- | :--- | :--- | :--- |
| **1. Etik Teknoloji ve Erken Uyarı** | Krizleri gerçekleşmeden önce, öğrenciyi fişlemeden erken sinyallerle tespit etmek. | Anonimleştirilmiş okul iklimi ve risk raporlama arayüzü; rehberlik birimlerine yönlendiren insan onaylı uyarı akışı. | Kitlesel gözetim yasağı, kimliksizleştirme (`anonymization`), yüz tanıma yasağı ve algoritmik önyargı denetimi. | Bağımsız akademik denetimden geçen sistem oranı ve yanlış alarm azaltımına dair yıllık şeffaflık raporu. |
| **2. Siber Güvenlik ve Dijital Okuryazarlık** | Dijital tehditlerin psikolojik ve fiziksel şiddete dönüşmesini engellemek. | Yaş grubuna uygun uygulamalı siber güvenlik müfredatı, güvenli bildirim kanalları ve okul içi dijital hijyen standartları. | İfade özgürlüğünü koruyan şeffaf içerik politikası; öğrenciler için güvenli ve cezalandırıcı olmayan yardım başvurusu. | Modülleri tamamlayan okul/öğretmen sayısı ve çevrim içi olaylara verilen ortalama kurumsal yanıt süresi. |
| **3. Bilimsel İş Birliği ve Açık Erişim** | Düşük bütçeli okullar dâhil her eğitim kurumuna eşit güvenlik kapasitesi kazandırmak. | Üniversite–okul eşleştirme ağı, açık kaynaklı kod ve yönerge kütüphanesi, çevrimdışı uygulanabilir kriz simülasyon setleri. | Açık lisanslama, yerel dil ve kültürel uyarlama hakkı, ticari bağımlılığı engelleyen şeffaf yönetişim. | Platforma erişen gönüllü kurum sayısı, yıllık düzenlenen ortak çalıştay ve simülasyon adedi. |

### 4 Katmanlı Güvenli Okul Yönetişim Modeli

![Privacy-First Güvenli Okul Teknik Mimarisi](./assets/privacy-first-architecture.svg)

| Katman | Sorumlu Yapı | Temel İşlev | Yasaklanan Uygulama |
| :--- | :--- | :--- | :--- |
| **Katman 1 — Veri ve Mahremiyet** | Yerel okul / ulusal veri koruma birimi | Anonimleştirme, veri minimizasyonu, şifreleme ve saklama süresi sınırları. | Ham biyometrik veri toplama, yüz tanıma ile takip ve üçüncü taraflara veri satışı. |
| **Katman 2 — İnsan-Merkezli Müdahale** | Eğitimli öğretmenler & psikososyal destek birimleri | Erken sinyalin insani değerlendirilmesi, öğrenciyle güvenli görüşme ve önleyici destek. | Algoritmik otomatik disiplin cezası, fişleme veya etiketleme. |
| **Katman 3 — Açık Kaynak ve Altyapı** | Üniversite konsorsiyumları & BM teknik çalışma grupları | Açık kaynak yazılım bakımı, güvenlik yamaları, çevrimdışı basılı kriz kılavuzları. | Tekelci kapalı lisans kilidi (`vendor lock-in`) ve belgelendirilmemiş güncellemeler. |
| **Katman 4 — Bağımsız Denetim** | Bağımsız akademik etik kurulları & çok paydaşlı izleme | Yıllık önyargı testi, mahremiyet etki değerlendirmesi ve şeffaf kamu raporu. | Gizli iç denetim, kamuoyundan saklanan kriz istisnaları. |

### 3 Fazlı Uygulama Yol Haritası

| Faz | Odak | Temel Çıktılar |
| :--- | :--- | :--- |
| **Faz 1 — Temel ve Standart** | Hukuki ve etik zeminin kurulması | Uluslararası etik yapay zekâ / mahremiyet çerçevesinin kabulü, açık kaynak lisanslama modelinin belirlenmesi ve gönüllü ülke/üniversite çalışma grubunun oluşturulması. |
| **Faz 2 — Pilot ve Eğitim** | Sınırlı ölçekte doğrulama | Farklı sosyoekonomik koşullardaki gönüllü okullarda hibrit (çevrim içi + çevrimdışı) pilot uygulama, ilk dijital okuryazarlık modüllerinin devreye alınması ve öğretmen eğitimleri. |
| **Faz 3 — Yaygınlaştırma ve Denetim** | Ölçeklenebilir küresel kapasite | İlk bağımsız yıllık etki raporunun yayımlanması, geri bildirimlerle açık kaynak araçların güncellenmesi ve üniversite–okul kriz simülasyonu ağının genişletilmesi. |

---

<a id="konusma-metinleri"></a>
## 🎤 Kürsü Konuşma Metinleri, Modere Oturum Kütüphanesi ve Hafıza Kartları

> [!IMPORTANT]
> **Altın Kural:** SÇT MUN kuralları gereği konuşmalarda kesinlikle **“ben / sen”** değil, **“biz / siz”** dili kullanılır. Doğrudan yapay zekâ üzerinden metin okumak yasaktır; bu metinler kürsüde anahtar kelimelerle akıcı, doğal ve göz teması kurularak sunulmak üzere hazırlanmıştır.

### 1. Açılış Konuşması (Süre: 1 Dakika)

> “Sayın Divan, değerli delegeler,
>
> Eğitim kurumları, yalnızca bilginin aktarıldığı binalar değil; insanlığın geleceğini şekillendiren güvenli ekosistemlerdir. Ancak bugün okullarda ve kampüslerde yaşanan şiddet, suç ve siber güvenlik krizleri, geleneksel ve tepkisel yöntemlerin artık yetersiz kaldığını açıkça göstermektedir.
>
> Massachusetts Institute of Technology olarak bizler, bu soruna bilimsel veri, etik teknoloji ve insan odaklı tasarımla yaklaşmayı savunuyoruz. Okulları korku ve katı gözetim ortamına çevirmek yerine; öğrenci mahremiyetini koruyan erken uyarı sistemleri, dijital okuryazarlık ve kanıt temelli kriz yönetimi modelleri geliştirmeliyiz.
>
> Komitede her öğrencinin güvenle öğrenebileceği bir uluslararası yönerge oluşturmak için tüm delegasyonlarla bilimsel ve yapıcı iş birliğine açık olduğumuzu belirtir, saygılarımızı sunarız.”

**Hafıza Kartı (`Cue Card`):** `Güvenli ekosistem` → `Tepkisel yöntemler yetersiz` → `Bilimsel veri + etik teknoloji + insan odaklı tasarım` → `Gözetim değil mahremiyet` → `Yapıcı iş birliği çağrısı`

**Sunum İpucu:** İlk cümleden sonra 1 saniye duraklayın; *"korku ve katı gözetim ortamı"* derken tonu alçaltıp *"mahremiyetini koruyan"* vurgusunda göz temasını salonun merkezine taşıyın.

---

### 2. Genel Konuşmacı Listesi — GSL Konuşması (Süre: 90 Saniye)

> “Sayın Divan, değerli delegeler,
>
> Okullarda şiddet ve suç krizlerini kalıcı biçimde azaltmak istiyorsak önce doğru veriye ve doğru analize ihtiyacımız var. Bugün pek çok eğitim kurumu, kriz yaşandıktan sonra tepki vermekte; ancak risk faktörlerini önceden tespit edecek bilimsel altyapıdan yoksun kalmaktadır. Öte yandan dijital mecralarda artan siber zorbalık ve manipülasyon, fiziksel şiddeti doğrudan tetikleyen bir unsura dönüşmüştür.
>
> Bizler, MIT delegasyonu olarak, teknolojiyi bir baskı veya gözetim aracı olarak değil; eğitim ortamlarını koruyan şeffaf ve etik bir kalkan olarak kullanmayı öneriyoruz. Anonimleştirilmiş verilerle çalışan erken uyarı sistemleri, psikososyal destek birimlerine zamanında müdahale imkânı tanır. Ayrıca üniversitelerin ve araştırma merkezlerinin geliştireceği açık kaynaklı dijital güvenlik araçları, ekonomik imkânları kısıtlı okulların da erişimine sunulmalıdır.
>
> Güvenlik ile özgürlük arasında bilimsel bir denge kurmak hepimizin sorumluluğudur. Kalan süremizi Divana devrediyoruz.”

**Hafıza Kartı (`Cue Card`):** `Doğru veri & analiz` → `Tepkisellik vs. erken risk tespiti` → `Siber zorbalık = fiziksel şiddet tetikleyicisi` → `Teknoloji = baskı değil etik kalkan` → `Anonim veri + psikososyal destek` → `Açık kaynak erişim eşitliği` → `Bilimsel denge + süre devri`

**Sunum İpucu:** Süre kaldığında *"Divana devrediyoruz"* yerine POI almak isterseniz *"Kalan süremizi sorulara devrediyoruz"* diyebilirsiniz (özellikle hazır olduğunuz konularda güçlü bir hakimiyet göstergesidir).

---

### 3. Modere Oturum (Moderated Caucus) Hazır Konuşma Kütüphanesi (7 Alt Konu)

<details>
<summary><b>📱 Alt Konu A: Siber Zorbalık ve Çevrim İçi Manipülasyonla Mücadele (45–60 sn)</b></summary>

> “Sayın Divan, değerli delegeler,
>
> Okul duvarları artık dijital dünyanın sınırlarını durdurmamaktadır. Çevrim içi zorbalık, nefret söylemi ve manipülasyon; öğrencilerin okul içindeki güven duygusunu doğrudan aşındırmakta ve fiziksel çatışmalara zemin hazırlamaktadır. Bizler bu soruna yalnızca yasaklarla değil, önleyici eğitim ve güvenli bildirim kanallarıyla yaklaşmalıyız.
>
> MIT delegasyonu olarak; öğrencilerin dijital tehditleri erken fark etmesini sağlayan uygulamalı dijital okuryazarlık modüllerinin ve kimliği koruyan güvenli raporlama hatlarının uluslararası yönergeye dâhil edilmesini öneriyoruz. Teşekkür ederiz.”

**Hafıza Kartı:** `Okul duvarları yetersiz` → `Çevrim içi risk = fiziksel etki` → `Yasak değil eğitim` → `Uygulamalı müfredat + güvenli bildirim`

</details>

<details>
<summary><b>🔐 Alt Konu B: Etik Yapay Zekâ, Anonimleştirme ve Öğrenci Mahremiyeti (45–60 sn)</b></summary>

> “Sayın Divan, değerli delegeler,
>
> Güvenlik adına öğrencilerin sürekli izlenmesi, eğitim ortamının temelindeki güven iklimini ortadan kaldırır. Bizler yüz tanıma ve kitlesel gözetim uygulamalarına açıkça karşıyız. Yapay zekâ araçları ancak anonimleştirilmiş verilerle, şeffaf biçimde ve bağımsız akademik denetim altında çalıştığında güvenilir kabul edilebilir.
>
> Unutmamalıyız ki algoritmalar yalnızca erken sinyal üretir; son karar ve müdahale her zaman eğitimli öğretmenlere ve psikososyal destek uzmanlarına ait olmalıdır. Mahremiyet ile güvenlik birbirinin rakibi değil, birbirini tamamlayan iki ilkedir.”

**Hafıza Kartı:** `Sürekli izleme = güven kaybı` → `Yüz tanımaya hayır` → `Anonim veri + bağımsız denetim` → `Algoritma = sinyal, uzman = karar`

</details>

<details>
<summary><b>🌐 Alt Konu C: Açık Kaynaklı Güvenlik Araçları ve Eğitimde Fırsat Eşitliği (45–60 sn)</b></summary>

> “Sayın Divan, değerli delegeler,
>
> Güvenli bir eğitim ortamı yalnızca yüksek bütçeli okulların ayrıcalığı olmamalıdır. Kapalı kaynaklı ve yüksek lisans maliyetli güvenlik yazılımları, kaynakları sınırlı bölgelerdeki okulları korumak yerine eşitsizliği daha da derinleştirmektedir.
>
> MIT delegasyonu olarak; üniversite konsorsiyumları ve uluslararası kuruluşların katkısıyla geliştirilecek açık kaynaklı erken uyarı, kriz simülasyonu ve eğitim modüllerinin tüm okullara ücretsiz sunulmasını savunuyoruz. Açık kod yalnızca eşitlik değil, aynı zamanda güvenlik ve şeffaflık güvencesidir.”

**Hafıza Kartı:** `Güvenlik ayrıcalık değil` → `Kapalı lisans = eşitsizlik` → `Üniversite konsorsiyumu + open-source` → `Açık kod = şeffaflık güvencesi`

</details>

<details>
<summary><b>🧠 Alt Konu D: Psikososyal Destek, Öğretmen Eğitimi ve Kriz Sonrası İyileşme (45–60 sn)</b></summary>

> “Sayın Divan, değerli delegeler,
>
> Hiçbir yazılım veya teknik protokol, kriz anında bir öğrencinin güvenle konuşabileceği eğitimli bir yetişkinin yerini tutamaz. Etkili bir okul güvenliği yönergesi; teknolojik erken uyarıyı güçlü bir psikososyal destek ağı ve düzenli öğretmen eğitimiyle birleştirmek zorundadır.
>
> Bizler, araştırma üniversiteleri ile yerel okullar arasında yıllık kriz simülasyonları ve rehberlik çalıştayları kurulmasını öneriyoruz. Böylece okullarımız yalnızca kriz öncesi önlemede değil, kriz sonrası iyileşme ve toplumsal güvenin yeniden inşasında da dayanıklı hâle gelecektir.”

**Hafıza Kartı:** `Yazılım ≠ insan teması` → `Psikososyal destek + öğretmen eğitimi` → `Üniversite–okul simülasyon ağı` → `Önleme + kriz sonrası iyileşme`

</details>

<details>
<summary><b>⚖️ Alt Konu E: Ulusal Egemenlik, Gönüllü Katılım ve Yerel Mevzuata Uyum (45–60 sn)</b></summary>

> “Sayın Divan, değerli delegeler,
>
> Kalıcı bir uluslararası yönerge, devletlerin eğitim politikalarına ve veri koruma mevzuatlarına saygı duyduğu ölçüde uygulanabilir olur. Bizler verilerin tek bir küresel merkeze zorla aktarılmasını öngörmüyoruz.
>
> Önerdiğimiz açık kaynaklı model, tamamen gönüllülük esasına dayalıdır ve her ülkenin kendi yasal sınırları içinde yerel olarak barındırılabilir. Ortak uluslararası standartları paylaşırken uygulama yetkisini yerel eğitim otoritelerinde bırakmak, en geniş uzlaşıyı ve en yüksek sahiplenmeyi sağlayacaktır.”

**Hafıza Kartı:** `Yerel mevzuata saygı` → `Zorunlu merkezi veri havuzu yok` → `Gönüllü katılım + yerel barındırma` → `Geniş uzlaşı`

</details>

<details>
<summary><b>🏫 Alt Konu F: Kırsal ve Düşük Altyapılı Okullar İçin Hibrit / Çevrimdışı Modeller (45–60 sn)</b></summary>

> “Sayın Divan, değerli delegeler,
>
> Her okul yüksek hızlı internete veya modern bilgisayar laboratuvarlarına sahip değildir; ancak her öğrenci aynı güvenlik hakkına sahiptir. Yalnızca çevrim içi teknolojilere dayalı bir yönerge, en çok desteğe ihtiyaç duyan kırsal okulları geride bırakma riski taşır.
>
> Bu nedenle bizler, açık kaynaklı güvenlik platformumuzun basılı ve çevrimdışı uygulanabilir kriz yönetimi kılavuzlarıyla, yüz yüze rehberlik şablonlarıyla ve düşük donanım gereksinimli modüllerle birlikte sunulmasını talep ediyoruz.”

**Hafıza Kartı:** `Altyapı farkı ≠ hak farkı` → `Kırsal okulları geride bırakmamak` → `Basılı + çevrimdışı kriz kılavuzları` → `Hibrit uygulama`

</details>

<details>
<summary><b>🚨 Alt Konu G: Ani Fiziksel Şiddet, Acil Müdahale ve Kriz Simülasyonları (45–60 sn)</b></summary>

> “Sayın Divan, değerli delegeler,
>
> Önleyici erken uyarı sistemleri riskleri azaltır; ancak ani gelişen fiziksel krizlere karşı hazır olma zorunluluğunu ortadan kaldırmaz. Güvenlik, yalnızca kriz anında ne yapılacağını kâğıda yazmakla değil, düzenli pratik ve açık görev dağılımıyla inşa edilir.
>
> Bizler, üniversitelerin kriz yönetimi uzmanlığıyla desteklenen yıllık acil durum tatbikatlarını ve sadeleştirilmiş okul güvenlik protokollerini öneriyoruz. Böylece panik yerine bilimsel koordinasyon, karmaşa yerine hızlı ve öğrenciyi koruyan müdahale öne çıkacaktır.”

**Hafıza Kartı:** `Önleme + acil hazırlık birlikte` → `Kâğıt üstünde değil pratikte` → `Yıllık simülasyon & görev dağılımı` → `Panik yerine koordinasyon`

</details>

---

### 4. Sponsor / Karar Taslağı Sunuş ve Kapanış Konuşması (Süre: 1 Dakika)

<details>
<summary><b>🏛️ Oylama Öncesi Karar Taslağı Savunma ve Kapanış Metni</b></summary>

> “Sayın Divan, değerli delegeler,
>
> Gün boyunca yürüttüğümüz müzakereler, güvenlik ile özgürlüğün birbirini dışlamadığını ortaya koymuştur. Masadaki bu karar taslağı; kitlesel gözetimi reddeden etik yapay zekâ standartlarını, tüm okullara ücretsiz erişilebilen açık kaynaklı erken uyarı araçlarını, güvenli öğrenci bildirim kanallarını, uygulamalı dijital okuryazarlığı ve insan odaklı psikososyal desteği tek bir dengeli çerçevede birleştirmektedir.
>
> Ayrıca gönüllü katılım, yerel mevzuata uyum, bağımsız akademik denetim ve çevrimdışı hibrit protokoller sayesinde her ülkenin ve her okulun kendi koşullarına göre uygulayabileceği kapsayıcı bir yol haritası sunmaktadır.
>
> Bilimi, mahremiyeti ve öğrenci güvenliğini merkeze alan bu yönergeye destek vermenizi rica ediyor; tüm delegasyonlara yapıcı katkıları için teşekkür ediyoruz.”

**Hafıza Kartı:** `Güvenlik + özgürlük dengesi` → `Etik YZ + açık kaynak + güvenli bildirim + psikososyal destek` → `Gönüllü + yerel uyum + hibrit` → `Destek çağrısı & teşekkür`

</details>

### Kürsü Retoriği ve Zamanlama Formülü

| Konuşma Süresi | Kanca / Problem | MIT Çözümü / Kanıt | Çağrı / Kapanış | Hedef Kelime Aralığı |
| :--- | :--- | :--- | :--- | :--- |
| **45 sn** (Modere) | 10 sn | 25 sn | 10 sn | ~85–100 kelime |
| **60 sn** (Açılış / Kapanış) | 15 sn | 30 sn | 15 sn | ~115–135 kelime |
| **90 sn** (GSL) | 20 sn | 50 sn | 20 sn | ~175–205 kelime |

---

<a id="bloklasma-stratejisi"></a>
## 🤝 Bloklaşma, Müttefiklik ve Paydaş Stratejisi

Serbest müzakere ve ortak çalışma kâğıdı aşamasında farklı önceliklere sahip delegasyonlarla yapıcı köprüler kurmak için rehber matris:

| Aktör / Delegasyon Profili | Ortak Çıkar Alanı | Yaklaşım Dili | Önerilecek Ortak Madde |
| :--- | :--- | :--- | :--- |
| **BM Ajansları (UNESCO / UNICEF vb.)** | Çocuk hakları, eğitimde güvenlik, kapsayıcılık ve sürdürülebilir standartlar. | “Bilimsel kapasitemizi uluslararası eğitim ve çocuk koruma standartlarıyla birleştirelim.” | Madde 1 (Açık Kaynak Platformu) & Madde 3 (Dijital Okuryazarlık) |
| **İnsan Hakları ve Veri Gizliliği Odaklı Delegasyonlar** | Öğrenci mahremiyeti, ayrımcılık karşıtlığı ve kitlesel gözetimin engellenmesi. | “Biz de fişlemeye ve kara kutu sistemlere karşıyız; gelin yasal/etik sınırları birlikte netleştirelim.” | Madde 2 (Etik YZ Standardı) & Madde 5 (Bağımsız Denetim) |
| **Teknoloji ve Araştırma Odaklı Delegasyonlar** | Bilimsel iş birliği, veri güvenliği, yenilikçi risk analizi ve üniversite ağları. | “Akademik konsorsiyum kurarak küresel ölçekte denetlenebilir açık modeller üretelim.” | Madde 4 (Üniversite–Okul Ağı) & Madde 9 (Siber Olay Protokolü) |
| **Gelişmekte Olan Ülke / Bütçe Hassasiyetli Delegasyonlar** | Düşük maliyet, erişilebilirlik, teknik kapasite aktarımı ve altyapı uyumu. | “Lisans yükü getirmeyen, açık kaynaklı ve çevrimdışı da çalışan modüllerle eşit erişim sağlayalım.” | Madde 1 (Açık Kaynak) & Madde 6 (Çevrimdışı Hibrit Protokoller) |
| **Güvenlik ve Egemenlik Odaklı Delegasyonlar** | Krizlere hızlı yanıt, kurumsal dayanıklılık ve ulusal hukuka tam uyum. | “Ulusal yetkiyi devretmeden, gönüllü ve yerel mevzuata uyumlu önleyici kapasite oluşturalım.” | Madde 7 (Gönüllü Pilot) & Madde 4 (Kriz Simülasyonları) |
| **Öğrenci / Sivil Toplum ve Rehberlik Odaklı Delegasyonlar** | Güvenli başvuru kanalları, zorbalık mağdurlarının korunması ve akran dayanışması. | “Öğrencilerin korkmadan yardım isteyebileceği anonim kanalları ve rehberlik ağını birlikte kuralım.” | Madde 8 (Güvenli Bildirim Kanalları) & Madde 10 (Çok Paydaşlı İzleme) |

### 15 Dakikalık Serbest Müzakere Liderlik Taktiği

1. **Dakika 0–2 (Konumlanma):** Açılış ve GSL'de not ettiğiniz 3–4 uyumlu delegasyonu tek bir masada toplayın; dağınık tartışmayı engelleyin.
2. **Dakika 2–6 (Çerçeve Sahiplenme):** Hazır Çalışma Kâğıdı iskeletini açın ve herkesin önceliğini tek bir ortak başlık altında görünür kılın (*“Gelin mahremiyet, açık kaynak ve eğitimi tek metinde birleştirelim”*).
3. **Dakika 6–12 (Madde Paylaşımı ve Uzlaşma):** Her delegasyona bir maddenin ifadesini iyileştirme sorumluluğu verin (sahiplenme duygusu oy garantiler); çekinceleri Madde 6–7'deki gibi esneklik cümleleriyle eritin.
4. **Dakika 12–15 (İmza ve Divan Teslimi):** Sponsor ve imza sahiplerini (`signatories`) netleştirin, kırmızı çizgileri son kez kontrol edip oturum bitmeden Divan'a teslime hazırlanın.

---

<a id="itiraz-savunma-matrisi"></a>
## 🛡️ Olası İtirazlar, Savunma Matrisi ve POI (Bilgi Talebi) Bankası

| Konu / Başlık | MIT Pozisyonu (Savunacağımız Tez) | Olası İtirazlara Karşı Hazır Yanıt |
| :--- | :--- | :--- |
| **Veri Gizliliği & Gözetim** | Öğrencileri fişleyen yüz tanıma veya kitlesel izleme sistemlerine karşıyız; tüm analizler anonim ve etik denetimli olmalıdır. | “Biz gözetimi değil, anonimleştirilmiş ve bağımsız denetime açık erken uyarı protokollerini savunuyoruz; mahremiyet ihlaline biz de karşıyız.” |
| **Bütçe & Eşitsizlik** | Güvenlik teknolojileri yalnızca zengin okullara değil, açık kaynak (`open-source`) modeliyle tüm dünyaya ulaştırılmalıdır. | “Çözümümüz yüksek lisans ücretli kapalı yazılımlar değil; üniversite konsorsiyumlarıyla geliştirilen açık kaynaklı ve ölçeklenebilir modüllerdir.” |
| **Psikososyal Destek** | Teknoloji tek başına çözüm değildir; rehberlik servisleri ve öğretmen eğitimiyle desteklenmelidir. | “Teknoloji sadece erken sinyal üretir; müdahalenin merkezinde her zaman eğitimli öğretmenler ve psikososyal destek birimleri yer almalıdır.” |
| **Algoritmik Önyargı** | Yapay zeka araçları ayrımcılık üretmemek için şeffaf ve denetlenebilir olmalıdır. | “Algoritmik önyargıları önlemek için tüm sistemler bağımsız akademik denetime ve yıllık etki raporlamasına açık olmalıdır.” |
| **Ulusal Egemenlik & Yerel Hukuk** | Uluslararası yönergeler devletlerin eğitim ve veri egemenliğini ihlal etmemelidir. | “Önerdiğimiz platform zorunlu bir merkezi veri havuzu değildir; gönüllü katılımla ve her ülkenin kendi veri koruma mevzuatına tam uyumla yerel olarak işletilir.” |
| **Kırsal / Çevrimdışı Okullar** | İnternet ve donanım kısıtı olan okullar güvenlik çerçevesinin dışında bırakılamaz. | “Açık kaynak modelimiz yalnızca çevrim içi yazılımdan ibaret değildir; düşük altyapılı okullar için çevrimdışı kriz kılavuzları ve basılı eğitim modüllerini de içerir.” |
| **Ani Fiziksel Şiddet / Acil Müdahale** | Önleyici sistemler acil durum protokollerini ortadan kaldırmaz, onlarla birlikte çalışır. | “Erken uyarı riskleri önceden azaltmayı hedefler; ani olaylar içinse üniversite–okul iş birliğiyle güncellenen açık ve düzenli acil müdahale simülasyonları öneriyoruz.” |
| **Öğretmen İş Yükü & Bürokrasi** | Güvenlik protokolleri öğretmenleri evrak yüküne boğmamalı, işlerini kolaylaştırmalıdır. | “Modelimiz öğretmenlere ek veri girişi yükü getirmek için değil; karmaşık kriz sürecini sadeleştirip rehberlik ve uzman desteğine hızlı erişim sağlamak için tasarlanmıştır.” |
| **Veri İhlali & Siber Saldırı Riski** | Erken uyarı platformları kendileri siber saldırı hedefi olmamalıdır. | “En güçlü savunma hiç toplamamaktır: veri minimizasyonu, uçtan uca şifreleme ve açık kaynaklı güvenlik denetimleriyle saldırı yüzeyi en aza indirilir.” |

### Zorlu POI Yanıt Formülü (3 Adım)

> **1. Kabul Et:** *“Sayın delege, bu kritik noktaya dikkat çektiğiniz için teşekkür ederiz.”*  
> **2. Çerçevele:** *“Bizim yaklaşımımızda güvenlik ile [mahremiyet / eşitlik / egemenlik] birbirinin alternatifi değil, ön koşuludur.”*  
> **3. Çözüme Bağla:** *“Bu nedenle taslağımızın [X.] maddesinde [somut güvence] mekanizmasını açıkça tanımlıyoruz.”*

### Stratejik Bilgi Talebi (`POI`) Soruları (10 Soru — 3 Kategori)

**Kategori 1: Mahremiyet, Etik ve Gözetim**
1. *“Sayın delege, önerdiğiniz güvenlik sistemlerinin öğrenci mahremiyetini ihlal etmemesini ve kitlesel gözetime dönüşmemesini hangi bağımsız denetim mekanizmasıyla güvence altına alacaksınız?”*
2. *“Önerdiğiniz teknolojilerin üretebileceği algoritmik önyargı veya hatalı risk etiketlemelerini önlemek için şeffaflık ve yıllık etki raporlaması öngörüyor musunuz?”*
3. *“Sisteminizde toplanan verilerin yetkisiz erişime veya siber saldırıya uğramasını engellemek için hangi veri minimizasyonu ilkelerini benimsiyorsunuz?”*
4. *“Bir öğrencinin hatalı biçimde ‘riskli’ etiketlenmesi hâlinde itiraz ve insan onaylı düzeltme mekanizmanız nedir?”*

**Kategori 2: Bütçe, Erişim ve Altyapı**
5. *“Bütçesi sınırlı olan okulların, bahsettiğiniz kapalı kaynaklı veya yüksek maliyetli güvenlik altyapısına nasıl eşit biçimde erişebileceğini açıklayabilir misiniz?”*
6. *“İnternet erişimi veya dijital donanımı yetersiz kırsal okullar için çözümünüzün çevrimdışı ve uygulanabilir bir karşılığı bulunmakta mıdır?”*
7. *“Tek seferlik donanım alımı sonrasında ortaya çıkacak yazılım lisansı ve bakım maliyetlerinin sürdürülebilirliğini nasıl sağlamayı planlıyorsunuz?”*

**Kategori 3: İnsan Odağı, Siber Güvenlik ve Uygulama**
8. *“Teknolojik müdahale dışındaki öğretmen eğitimi ve psikososyal destek kapasitesini karar taslağınızda nasıl konumlandırmayı planlıyorsunuz?”*
9. *“Çevrim içi zorbalık ve dijital manipülasyon vakalarını fiziksel şiddete dönüşmeden önce tespit edebilecek hangi önleyici mekanizmaları öngörüyorsunuz?”*
10. *“Önerdiğiniz yönergenin ulusal veri koruma yasalarıyla çelişmeden farklı ülkelerde uygulanabilmesi için hangi gönüllülük ve yerelleştirme güvencelerini sunuyorsunuz?”*

---

<a id="kriz-senaryolari"></a>
## 🚨 Kriz Senaryoları ve Acil Komite Müdahale Rehberi

Oturum sırasında Divan tarafından sürpriz bir **kriz güncellemesi (`crisis update`)** verilmesi ihtimaline karşı MIT'in ilk 60 saniye refleksi ve hazır yönerge maddeleri:

| Kriz Senaryosu | MIT'in İlk 60 sn Kürsü Tepkisi | Önerilecek Acil Yönerge Maddesi |
| :--- | :--- | :--- |
| **1. Okul Ağı Veri Sızıntısı** *(Öğrencilerin disiplin/rehberlik kayıtlarının sızdırılması)* | *"Bu olay, merkezi ve kimlikli veri depolamanın neden kabul edilemez olduğunu göstermiştir. Çözüm daha az şeffaflık değil, veri minimizasyonu ve açık güvenlik denetimidir."* | Etkilenen sistemlerin geçici olarak askıya alınması, kişisel verilerin derhâl kimliksizleştirilmesi ve bağımsız siber olay müdahale protokolünün devreye alınması. |
| **2. Viral Siber Zorbalık Sonrası Kampüs Şiddeti** *(Çevrim içi linç ve hedef göstermenin fiziksel kavgaya dönüşmesi)* | *"Dijital mecra ile okul koridoru arasında artık bir sınır yoktur. Anında cezalandırmanın yanında güvenli ihbar hattı ve kriz sonrası psikososyal müdahale zorunludur."* | Okul içi anonim bildirim kanalının aktifleştirilmesi, mağdur ve tanık öğrenciler için acil rehberlik desteği ve hızlı dijital okuryazarlık oturumu düzenlenmesi. |
| **3. Yüz Tanıma Sisteminin Hatalı Öğrenci Fişlemesi** *(Ayrımcı/yanlış alarm nedeniyle masum öğrencinin suçlanması)* | *"Biz tam da bu nedenle yüz tanıma ve kara kutu gözetimine baştan beri karşıyız. İnsan onayını atlayan hiçbir algoritma eğitim ortamında kullanılamaz."* | Biyometrik gözetim araçlarının okul ortamlarında durdurulması, hatalı kararların derhâl silinmesi ve bağımsız akademik önyargı denetiminin zorunlu hâle getirilmesi. |
| **4. Ani Uluslararası / Ulusal Bütçe Kesintisi** *(Ticari güvenlik lisanslarının ödenememesi)* | *"Kapalı kaynaklı çözümlere bağımlılık okulları kriz anında savunmasız bırakır. Açık kaynak ve üniversite iş birliği bu kırılganlığa karşı tek kalıcı sigortadır."* | Lisans bağımlılığını kaldıran açık kaynaklı modüllere geçiş takviminin başlatılması ve üniversite–okul ağı üzerinden ücretsiz çevrimdışı kılavuzların dağıtılması. |

---

<a id="karar-taslagi"></a>
## 📜 Tam Karar Taslağı (Draft Resolution) Paketi ve Değişiklik Stratejisi

> [!TIP]
> **Taslak Yazım Kuralları:**  
> - **Giriş (`Preambulatory`) maddeleri** italik başlangıç ifadesiyle başlar ve her biri **virgül (`,`)** ile biter.  
> - **Operatif (`Operative`) maddeler** kalın etkin fiille başlar, her biri **noktalı virgül (`;`)** ile biter ve **son madde nokta (`.`)** ile tamamlanır.

### Giriş ve Operatif Fiiller Hızlı Tablosu

| Giriş İfadeleri (Durum / Dayanak) | Operatif Fiiller (Somut Eylem) |
| :--- | :--- |
| *Hatırlatarak,* / *Not ederek,* / *Farkında olarak,* | **Önerir;** / **Teşvik eder;** / **Tavsiye eder;** |
| *Endişe duyarak,* / *Vurgulayarak,* / *Kabul ederek,* | **Talep eder;** / **Destekler;** / **Çağrıda bulunur;** |
| *Teyit ederek,* / *Bilincinde olarak,* / *Takdir ederek,* | **Kararlaştırır;** / **Öngörür;** / **Tevdi eder;** |

### Hazır Giriş (Preambulatory) Maddeleri (8 Madde)

*BM Çocuk Haklarına Dair Sözleşme’nin* her çocuğun güvenli, şiddetten uzak ve saygın bir ortamda eğitim alma hakkını güvence altına alan ilkelerini *hatırlatarak*,

*Güvenli Okullar Bildirgesi* ile UNESCO ve UNICEF’in okul içi şiddeti, zorbalığı ve dijital riskleri önlemeye yönelik uluslararası rehber çalışmalarını *not ederek*,

*UNESCO’nun 2021 tarihli Yapay Zekâ Etiği Tavsiye Kararı’nda* yer alan insan gözetimi, şeffaflık, ayrımcılık karşıtlığı ve veri mahremiyeti ilkelerini *teyit ederek*,

Fiziksel şiddet ile çevrim içi zorbalık, nefret söylemi ve dijital manipülasyon arasındaki bağlantının eğitim ortamlarındaki güven iklimini zayıflattığından *derin endişe duyarak*,

Öğrenci verilerinin kitlesel gözetim, biyometrik izleme veya izinsiz fişleme amacıyla kullanılmasının temel hakları ihlal ederek okul içi güven duygusunu zedeleyebileceğini *vurgulayarak*,

Teknoloji tabanlı güvenlik araçlarının yalnızca yüksek bütçeli okulların erişimine açık olmasının küresel eğitim eşitliğini derinleştirdiğinin *farkında olarak*,

Ekonomik ve teknik imkânları kısıtlı eğitim kurumlarının güvenlik çözümlerine eşit erişiminde açık bilim ve açık kaynaklı iş birliğinin belirleyici rolünü *kabul ederek*,

Sürdürülebilir okul güvenliğinin ancak eğitimli öğretmenlerin, psikososyal destek birimlerinin ve çok paydaşlı şeffaf yönetişimin merkezde olduğu insan odaklı bir yaklaşımla sağlanabileceğinin *bilincinde olarak*,

### Hazır Operatif Maddeler (`Operative Clauses` — 10 Madde)

Serbest müzakere sırasında doğrudan kullanılabilecek tam 10 maddelik stratejik paket:

1. **Açık Kaynaklı Güvenli Okul Veri Platformu:** Birleşmiş Milletler ve akademik araştırma kurumlarının iş birliğiyle, üye devletlerin ve okulların ücretsiz erişebileceği, öğrenci kimlik bilgilerini anonimleştiren ve okul içi şiddet ile kriz verilerini analiz eden açık kaynaklı bir raporlama ve erken uyarı platformunun kurulmasını **önerir**;
2. **Etik Yapay Zeka ve Mahremiyet Standardı:** Eğitim ortamlarında kullanılan tüm dijital güvenlik ve erken uyarı yazılımlarının; öğrenci mahremiyetini koruyan, kitlesel gözetimi ve yüz tanımaya dayalı öğrenci fişlemesini yasaklayan ve algoritmik şeffaflığı zorunlu kılan uluslararası etik standartlara tabi tutulmasını **teşvik eder**;
3. **Dijital Okuryazarlık ve Siber Güvenlik Müfredatı:** Ortaöğretim ve yükseköğretim kurumlarında öğrencilerin siber zorbalık, çevrim içi manipülasyon ve dijital tehditlere karşı bilinçlendirilmesi amacıyla uygulamalı dijital okuryazarlık ve siber güvenlik eğitim modüllerinin yaygınlaştırılmasını **talep eder**;
4. **Üniversite–Okul Kriz Yönetimi İş Birliği Ağı:** Araştırma üniversiteleri ile yerel okullar arasında, kriz yönetimi simülasyonları, psikososyal destek metodolojileri ve güvenli kampüs tasarımı konularında yıllık bilgi paylaşımı ve eğitim çalıştayları düzenlenmesini **destekler**;
5. **Bağımsız Etik Denetim ve Yıllık Etki Raporlaması:** Erken uyarı ve dijital güvenlik araçlarının algoritmik önyargı, ayrımcılık ve mahremiyet ihlali risklerine karşı bağımsız akademik kurullar tarafından düzenli olarak denetlenmesini ve sonuçların kamuoyuyla yıllık şeffaf etki raporları hâlinde paylaşılmasını **tavsiye eder**;
6. **Düşük Altyapılı Okullar İçin Hibrit ve Çevrimdışı Kriz Protokolleri:** İnternet erişimi veya dijital donanımı sınırlı olan okulların yönerge kapsamı dışında kalmaması adına, açık kaynaklı modüllerin basılı ve çevrimdışı uygulanabilir kriz yönetimi kılavuzlarıyla desteklenmesini **çağrıda bulunur**;
7. **Gönüllü Katılımlı Uluslararası Destek ve Pilot Uygulama Mekanizması:** Programlara katılımın ulusal mevzuata uyum temelinde gönüllülük esasına dayandırılmasını ve yönergenin etkinliğini ölçmek üzere farklı sosyoekonomik bölgelerde aşamalı pilot uygulamalar yürütülmesini **kararlaştırır**;
8. **Güvenli ve Anonim Öğrenci Bildirim Kanalları:** Öğrencilerin şiddet, zorbalık ve dijital tehditleri misilleme korkusu olmadan bildirebileceği, kimliği koruyan ve cezalandırıcı değil destekleyici yönlendirme sunan güvenli başvuru mekanizmalarının her okul düzeyinde kurulmasını **teşvik eder**;
9. **Veri Güvenliği ve Siber Olay Müdahale Protokolü:** Okul güvenlik platformlarında veri minimizasyonu ve şifreleme ilkelerinin zorunlu kılınmasını, olası siber saldırı veya veri sızıntılarına karşı standart bir acil müdahale ve bilgilendirme protokolünün geliştirilmesini **önerir**;
10. **Çok Paydaşlı İzleme ve Sürekli Güncelleme Çerçevesi:** Eğitim bakanlıkları, araştırma üniversiteleri, öğretmen sendikaları, psikososyal destek uzmanları ve öğrenci temsilcilerinden oluşan danışma yapıları aracılığıyla uluslararası yönergenin ortaya çıkan yeni dijital ve fiziksel tehditlere göre periyodik olarak güncellenmesini **destekler**.

---

<details>
<summary><b>📄 Tam Örnek Karar Taslağı (Draft Resolution 1.1)</b></summary>

```text
KARAR TASLAĞI 1.1 — SÇT MUN 2026
Konu: Okullarda Şiddet, Suç ve Güvenlik Krizleri: Eğitim Ortamlarının Korunması İçin Uluslararası Yönerge Hazırlanması
Ana Sunucular (Sponsors): Massachusetts Institute of Technology (MIT), [Müttefik 1], [Müttefik 2]
İmza Sahipleri (Signatories): [UNESCO], [UNICEF], [Ülke Delegasyonları]

Komite,

BM Çocuk Haklarına Dair Sözleşme’nin her çocuğun güvenli eğitim hakkını koruyan ilkelerini hatırlatarak,
Güvenli Okullar Bildirgesi ile UNESCO ve UNICEF’in önleyici rehber çalışmalarını not ederek,
UNESCO’nun 2021 tarihli Yapay Zekâ Etiği Tavsiye Kararı ilkelerini teyit ederek,
Siber zorbalık ve dijital manipülasyonun fiziksel şiddeti tetiklemesinden derin endişe duyarak,
Kitlesel gözetimin eğitim ortamındaki güven iklimini zedeleyebileceğini vurgulayarak,
Açık kaynaklı bilimsel iş birliğinin eşit erişimdeki kritik rolünü kabul ederek,

1. BM ve araştırma kurumları iş birliğiyle ücretsiz, anonimleştirilmiş ve açık kaynaklı bir Güvenli Okul Veri Platformu kurulmasını önerir;
2. Okul güvenlik yazılımlarında kitlesel gözetimi yasaklayan ve algoritmik şeffaflığı zorunlu kılan uluslararası etik standartları teşvik eder;
3. Uygulamalı dijital okuryazarlık ve siber güvenlik eğitim modüllerinin yaygınlaştırılmasını talep eder;
4. Araştırma üniversiteleri ile yerel okullar arasında yıllık kriz simülasyonu ve psikososyal destek çalıştaylarını destekler;
5. Bağımsız akademik kurullarca yürütülecek yıllık etik denetim ve şeffaf etki raporlamasını tavsiye eder;
6. Düşük altyapılı okullar için basılı ve çevrimdışı uygulanabilir hibrit kriz protokolleri hazırlanmasına çağrıda bulunur;
7. Gönüllü katılım, ulusal mevzuata uyum ve farklı bölgelerde aşamalı pilot uygulamalar yürütülmesini kararlaştırır;
8. Kimliği koruyan, cezalandırıcı olmayan güvenli öğrenci bildirim kanallarının kurulmasını teşvik eder;
9. Veri minimizasyonu, şifreleme ve siber olay müdahale protokollerinin benimsenmesini önerir;
10. Çok paydaşlı danışma yapılarıyla yönergenin periyodik olarak güncellenmesini destekler.
```

</details>

<details>
<summary><b>📝 Ortak Çalışma Kâğıdı (Working Paper) Şablonu</b></summary>

```markdown
ÇALIŞMA KÂĞIDI (WORKING PAPER) — SÇT MUN 2026
Gündem: Okullarda Şiddet, Suç ve Güvenlik Krizleri
Ana Sunucular (Sponsors): MIT, [Müttefik Delegasyon 1], [Müttefik Delegasyon 2]
İmza Sahipleri (Signatories): [Delegasyon Listesi]

1. Amaç ve Kapsam
   [Önleyici, mahremiyet öncelikli ve açık kaynaklı güvenli okul çerçevesinin kısa özeti]

2. Temel İlkeler
   - Kitlesel gözetim ve yüz tanıma uygulamalarının reddi
   - Anonimleştirilmiş veri ve bağımsız akademik denetim
   - İnsan odaklı müdahale (öğretmenler + psikososyal destek)
   - Düşük bütçeli / çevrimdışı okullar için eşit ve ücretsiz erişim

3. Çekirdek Eylem Maddeleri
   - Madde 1: [Açık Kaynaklı Platform]
   - Madde 2: [Etik YZ & Mahremiyet Standardı]
   - Madde 3: [Dijital Okuryazarlık Müfredatı]
   - Madde 4: [Üniversite–Okul İş Birliği & Simülasyon Ağı]
   - Madde 5: [Denetim, Hibrit Uygulama, Güvenli Bildirim & Pilot Mekanizma]
```

</details>

<details>
<summary><b>✏️ Değişiklik Önergesi (Amendment) Şablonları (Ekleme / Çıkarma / Değiştirme)</b></summary>

- **Ekleme (`Add`):** *"Karar taslağının [X.] operatif maddesinin sonuna, '...ve ulusal veri koruma mevzuatına uygun olarak yerel düzeyde barındırılmasını' ifadesinin eklenmesi için değişiklik önergesi sunuyoruz."*
- **Çıkarma (`Strike`):** *"Öğrenci mahremiyetini ve kitlesel gözetim yasağını ihlal etme riski nedeniyle [X.] operatif maddede yer alan '[sorunlu ifade]' ibaresinin çıkarılmasını öneriyoruz."*
- **Değiştirme (`Replace`):** *"[X.] operatif maddede yer alan '[eski ifade]' ibaresinin, kapsayıcılığı ve eşit erişimi güvence altına almak amacıyla '[yeni ifade]' şeklinde değiştirilmesini öneriyoruz."*

</details>

---

<a id="usul-rehberi"></a>
## ⚡ Hızlı Usul, Önerge ve Komut Rehberi

| Komut / Aşama | Kürsüde Söylenecek Hazır İfade | Konuşmacıyı Böler mi? | Kritik Kural / Öncelik |
| :--- | :--- | :---: | :--- |
| **Yoklama (1. Oturum)** | `"Mevcut"` veya `"Mevcut ve Oy Kullanacak"` | — | `"Mevcut ve Oy Kullanacak"` dersen çekimser oy veremezsin. |
| **Modere Oturum Önergesi** | `"10 dakika toplam süreli, her konuşmacı için 45 saniye olacak şekilde, [Alt Konu] başlıklı bir önerge sunmak istiyoruz."` | Hayır | Önce placard kaldır, `"ÖNERGE"` de ve Başkanın söz vermesini bekle. |
| **Serbest Müzakere Önergesi** | `"15 dakikalık bir serbest müzakere önergesi sunuyoruz."` | Hayır | Bloklaşma ve taslak yazımı için kullanılır; alt konu gerekmez. |
| **Süre Devri (`GSL`)** | `"Kalan süremizi Divana / sorulara / [Ülke] delegasyonuna devrediyoruz."` | — | Yalnızca Genel Konuşmacı Listesi konuşmasında kullanılır. |
| **Ayrıcalık Talebi** | `"Ayrıcalık Talebi: Konuşmacıyı duyamıyoruz."` | **Evet** | Fiziksel konfor/işitme sorunu gibi acil durumlarda en yüksek öncelik. |
| **Usul İhlali Bildirimi** | `"Usul İhlali Bildirimi"` | **Evet** | Divan veya konuşmacı prosedür hatası yaptığında anında bildirilir. |
| **Değişiklik Önergesi** | `"Karar taslağının [X.] uygulama maddesinin değiştirilmesi için bir önerge sunmak istiyoruz."` | Hayır | Gerekçeni ve önerdiğin yeni metni net biçimde açıkla. |
| **Bilgi Talebi (`POI`)** | `"Bilgi Talebi: Konuşmacıya kısa bir soru yöneltmek istiyoruz."` | Hayır | Konuşmacı veya Divan kabul ederse sorulur; kısa ve net olmalıdır. |
| **Usul Hakkında Soru** | `"Usul hakkında bir sorumuz var: Şu anki oylama prosedürünü açıklayabilir misiniz?"` | Hayır | Süreç belirsizliğini gidermek için Divana yöneltilir. |
| **Cevap Hakkı (`Right of Reply`)** | `"Delegasyonumuza yönelik doğrudan ifadeler nedeniyle cevap hakkı talep ediyoruz."` | Hayır | Doğrudan kurum/ülke itibarına yönelik iddialarda Divan onayıyla kullanılır. |
| **Tartışmayı Kapatma / Oylamaya Geçiş** | `"Tartışmayı kapatıp mevcut karar taslağını oylamaya geçme önergesi sunuyoruz."` | Hayır | Yeterli müzakere sonrası blok hazırken verilir; nitelikli çoğunluk gerekebilir. |
| **Oturuma Ara / Erteleme** | `"Oturuma [X] dakika ara verilmesi için önerge sunuyoruz."` / `"Oturumun ertelenmesini öneriyoruz."` | Hayır | Oturum sonlarında veya müzakere tıkanıklığında Divan takdirine sunulur. |

> [!NOTE]
> **Önerge Oylama Önceliği (Yüksekten Düşüğe):**  
> `1. Oturumu Erteleme` → `2. Oturuma Ara Verme` → `3. Tartışmayı Kapatma (Oylamaya Geçiş)` → `4. Serbest Müzakere (En uzun süreli olan öne alınır)` → `5. Modere Oturum (Toplam süresi en uzun / en kapsamlı olan önce oylanır)`. *(Kesin sıralama Divan Başkanlığının iç tüzüğüne göre uygulanır.)*

### MIT'in Gündemi Yönlendirecek 6 Hazır Modere Oturum Önergesi

1. **Etik Yapay Zekâ ve Mahremiyet (10 dk / 45 sn):**  
   `"10 dakika toplam süreli, her konuşmacı için 45 saniye olacak şekilde, 'Okullarda Etik Yapay Zekâ ve Öğrenci Mahremiyetinin Korunması' başlıklı bir modere oturum önergesi sunmak istiyoruz."`
2. **Siber Zorbalık ve Dijital Okuryazarlık (9 dk / 45 sn):**  
   `"9 dakika toplam süreli, her konuşmacı için 45 saniye olacak şekilde, 'Siber Zorbalık ve Çevrim İçi Manipülasyonla Önleyici Mücadele' başlıklı bir modere oturum önergesi sunmak istiyoruz."`
3. **Açık Kaynak ve Fırsat Eşitliği (12 dk / 60 sn):**  
   `"12 dakika toplam süreli, her konuşmacı için 60 saniye olacak şekilde, 'Açık Kaynaklı Güvenlik Araçları ve Düşük Bütçeli Okulların Erişimi' başlıklı bir modere oturum önergesi sunmak istiyoruz."`
4. **Psikososyal Destek ve Kriz Simülasyonları (10 dk / 50 sn):**  
   `"10 dakika toplam süreli, her konuşmacı için 50 saniye olacak şekilde, 'Öğretmen Eğitimi, Psikososyal Destek ve Üniversite–Okul Kriz Ağı' başlıklı bir modere oturum önergesi sunmak istiyoruz."`
5. **Güvenli Bildirim ve Veri Güvenliği (8 dk / 40 sn):**  
   `"8 dakika toplam süreli, her konuşmacı için 40 saniye olacak şekilde, 'Okullarda Anonim Bildirim Kanalları ve Siber Olay Müdahale Protokolleri' başlıklı bir modere oturum önergesi sunmak istiyoruz."`
6. **Kırsal Okullar ve Ulusal Uyum (10 dk / 45 sn):**  
   `"10 dakika toplam süreli, her konuşmacı için 45 saniye olacak şekilde, 'Düşük Altyapılı Okullar İçin Hibrit Modeller ve Yerel Mevzuata Uyum' başlıklı bir modere oturum önergesi sunmak istiyoruz."`

---

<a id="terimler-sozlugu"></a>
## 📖 MUN Diplomatik Terimler Sözlüğü (Türkçe – İngilizce)

| Türkçe Terim | İngilizce Karşılığı | Komitedeki Pratik Anlamı |
| :--- | :--- | :--- |
| **Divan / Başkanlık** | `Chair / Dais` | Oturumu yöneten, söz hakkı veren ve usulü uygulayan yönetim heyeti. |
| **Yaka Kartı / Ülke Tabelası** | `Placard` | Söz almak, önerge vermek ve oy kullanmak için kaldırılan delegasyon kartı. |
| **Genel Konuşmacı Listesi** | `General Speakers' List (GSL)` | Gündem genelinde konuşmaların yapıldığı ana konuşmacı sırası. |
| **Modere Oturum** | `Moderated Caucus` | Belirli bir alt konu, toplam süre ve konuşmacı süresiyle yürütülen yapılandırılmış oturum. |
| **Serbest Müzakere** | `Unmoderated Caucus` | Delegelerin masalarından kalkıp bloklaşma ve taslak yazımı yaptığı serbest oturum. |
| **Çalışma Kâğıdı** | `Working Paper` | Resmi karar taslağından önce hazırlanan ortak fikir ve çözüm taslağı. |
| **Karar Taslağı** | `Draft Resolution` | Giriş ve operatif maddelerden oluşan, oylanarak kabul edilecek resmi belge. |
| **Giriş Maddesi** | `Preambulatory Clause` | Sorunun çerçevesini ve hukuki dayanaklarını açıklayan, virgülle biten bölüm. |
| **Operatif (Uygulama) Madde** | `Operative Clause` | Somut çözüm ve eylem çağrılarını içeren, noktalı virgülle biten numaralı madde. |
| **Ana Sunucu** | `Sponsor` | Taslağın yazımına öncülük eden ve metni komitede savunan delegasyon. |
| **İmza Sahibi** | `Signatory` | Taslağın oylamaya veya tartışmaya açılmasına izin veren imza sahibi delegasyon (kabul oyu zorunlu değildir). |
| **Değişiklik Önergesi** | `Amendment` | Resmi karar taslağına madde ekleme, çıkarma veya değiştirme talebi. |
| **Dostane Değişiklik** | `Friendly Amendment` | Tüm ana sunucuların (`sponsors`) onayladığı, oylamaya gerek kalmadan eklenen değişiklik. |
| **Dostane Olmayan Değişiklik** | `Unfriendly Amendment` | Ana sunuculardan en az birinin reddettiği, komite oylaması gerektiren değişiklik. |
| **Bilgi Talebi** | `Point of Information (POI)` | Konuşmacıya konuşması veya pozisyonu hakkında kısa soru yöneltme hakkı. |
| **Usul İhlali Bildirimi** | `Point of Order` | Oturum sırasında yapılan prosedür hatasını Divan'a bildirme komutu. |
| **Ayrıcalık Talebi** | `Point of Personal Privilege` | Ses, sıcaklık, işitme veya fiziksel engel kaynaklı acil kişisel talep. |
| **Cevap Hakkı** | `Right of Reply` | Kurum/ülke itibarına yönelik doğrudan ifadelere karşı talep edilen yanıt hakkı. |
| **Süre Devri** | `Yield` | GSL konuşmasında kalan süreyi Divana, sorulara veya başka bir delegeye aktarma. |
| **Yeter Sayı** | `Quorum` | Oturumun başlaması veya oylama yapılabilmesi için gereken asgari delege sayısı. |

---

<a id="not-ve-kontrol-listesi"></a>
## ✉️ Diplomatik Not Şablonları, Oturum Planı ve Kontrol Listesi

### Oturum Görevlisi Aracılığıyla İletilecek Örnek Notlar (6 Senaryo)

**1. Genel İş Birliği Notu (Temel Şablon):**
> **Gönderen:** MIT (Massachusetts Institute of Technology)  
> **Alıcı:** [UNESCO / UNICEF / İlgili Ülke Delegasyonu]  
> “Sayın delege, okullarda şiddet ve siber zorbalığın önlenmesi için açık kaynaklı erken uyarı sistemleri ve dijital okuryazarlık üzerine ortak bir karar taslağı hazırlamak istiyoruz. Bir sonraki serbest müzakerede iş birliğine açık mısınız?”

**2. Ortak Taslak / Blok Daveti Notu:**
> **Gönderen:** MIT (Massachusetts Institute of Technology)  
> **Alıcı:** [Müttefik Delegasyon]  
> “Sayın delege, konuşmanızda vurguladığınız [veri gizliliği / fırsat eşitliği / psikososyal destek] ilkesi bizim politika çerçevemizle örtüşüyor. Bir sonraki serbest müzakerede çalışma kâğıdımızı birleştirip ortak bir madde yazmak ister misiniz?”

**3. İtiraz Giderme / Uzlaşma Notu:**
> **Gönderen:** MIT (Massachusetts Institute of Technology)  
> **Alıcı:** [Çekincesi Olan Delegasyon]  
> “Sayın delege, önerdiğimiz erken uyarı platformuyla ilgili [yerel mevzuat / çevrimdışı erişim / denetim] konusundaki hassasiyetinizi önemsiyoruz. Çekincenizi giderecek ek bir güvence cümlesini birlikte kaleme almayı öneriyoruz; uygun musunuz?”

**4. Dostane Değişiklik Önergesi (`Friendly Amendment`) Notu:**
> **Gönderen:** MIT (Massachusetts Institute of Technology)  
> **Alıcı:** [Taslak Ana Sunucusu]  
> “Sayın delege, taslağınızın [X.] maddesini güçlü buluyoruz. Kapsayıcılığı artırmak adına '[kısa ek ifade]' ibaresinin dostane değişiklik olarak eklenmesi konusunda görüşünüzü almak isteriz.”

**5. İmza Sahipliği (`Signatory`) Toplama Notu:**
> **Gönderen:** MIT (Massachusetts Institute of Technology)  
> **Alıcı:** [Kararsız / Gözlemci Delegasyon]  
> “Sayın delege, taslağımız gönüllü katılım ve mahremiyet öncelikli bir çerçeve sunmaktadır. Metnin komitede daha geniş tartışılabilmesi için yalnızca tartışmaya açma amaçlı imza sahibi (`signatory`) olarak destek verir misiniz?”

**6. Kriz Güncellemesi Sonrası Hızlı Koordinasyon Notu:**
> **Gönderen:** MIT (Massachusetts Institute of Technology)  
> **Alıcı:** [Blok Müttefikleri]  
> “Sayın delege, yeni kriz güncellemesine karşı Madde 9 (Siber Olay Müdahale) ve Madde 6 (Çevrimdışı Protokol) ekseninde ortak bir ek madde sunmayı öneriyoruz. Bir sonraki oturumda ortak önerge verelim mi?”

---

### Konferans Günü Oturum Akış Stratejisi (10.00 – 17.30)

| Zaman Dilimi | Oturum Aşaması | MIT Delegasyonu Öncelikli Hedefi |
| :--- | :--- | :--- |
| **10.00 – 10.45** | Kayıt, Yoklama ve Açılış | `"Mevcut"` yoklaması (çekimser hakkını korur), 1 dakikalık açılış konuşmasıyla bilimsel denge çerçevesini kurmak ve ilk potansiyel müttefikleri belirlemek. |
| **10.45 – 12.30** | GSL ve İlk Modere Oturumlar | 90 sn GSL sunumu; 1–2 hazır modere oturum önergesiyle gündemi *etik teknoloji*, *siber zorbalık* ve *açık kaynak* başlıklarına yönlendirmek. |
| **12.30 – 14.00** | Öğle Arası & Gayriresmi Ağ Kurma | UNESCO/UNICEF, veri gizliliği ve bütçe hassasiyetli delegasyonlarla taslak iskeletini hizalamak; kimin hangi maddeyi sahipleneceğini netleştirmek. |
| **14.00 – 15.15** | Serbest Müzakere & Çalışma Kâğıdı | 15 dk liderlik taktiğiyle ortak çalışma kâğıdını tamamlamak, imza sahiplerini (`signatories`) toplamak ve çekinceleri esneklik maddeleriyle gidermek. |
| **15.15 – 16.30** | Karar Taslağı Tartışması & Değişiklikler | 10 operatif maddelik çekirdek paketi savunmak, 3 adımlı formülle POI yanıtlamak, dostane değişikliklerle uzlaşma alanını büyütmek. |
| **16.30 – 17.30** | Savunma, Kapanış & Nihai Oylama | Tartışmayı kapatma / oylamaya geçiş önergesini doğru anda vermek, 1 dakikalık kapanış konuşmasıyla geniş destek toplamak. |

---

### Konferans Günü Kontrol Listesi

**Kıyafet & Ekipman**
- [ ] **Kıyafet (`Business Formal`):** Takım elbise veya blazer, klasik gömlek ve resmi ayakkabı. *(Kot, tişört, spor ayakkabı yasak.)*
- [ ] **Delege Dosyası:** [`sct_mun_mit_hazirlik.html`](./sct_mun_mit_hazirlik.html) dosyasının A4 PDF çıktısı veya çevrimdışı açık sekmesi.
- [ ] **Kırtasiye:** Placard, diplomatik not kâğıtları, kalemler ve işaretleyici.
- [ ] **Zihin Haritası:** [`assets/mit_mun_zihin_haritasi.svg`](./assets/mit_mun_zihin_haritasi.svg) baskısı veya hızlı erişim kopyası.

**Kürsü & Dil Disiplini**
- [ ] **Hitap Dili:** Tüm konuşmalarda yalnızca `"biz / siz"` kullanımı (`"ben / sen"` yok).
- [ ] **Doğal Sunum:** Yapay zekâdan doğrudan metin okumamak; hafıza kartlarıyla göz teması kurarak konuşmak.
- [ ] **Kaynak Disiplini:** Kaynağı belirsiz veya doğrulanmamış istatistik paylaşmamak.
- [ ] **Süre Yönetimi:** 45 sn / 60 sn / 90 sn sınırlarını aşmadan güçlü bir kapanış cümlesiyle bitirmek.

**Müzakere & Etik**
- [ ] **Not İletimi:** Mesajları başka delegelere elden uzatmamak; daima oturum görevlisi üzerinden iletmek.
- [ ] **Gossip Box:** Saygı çerçevesinde eğlence alanını değerlendirmek.
- [ ] **Kırmızı Çizgi Kontrolü:** İmzalanan veya desteklenen maddelerin kitlesel gözetim, yüz tanıma veya kapalı kaynak tekeli içermediğini doğrulamak.
- [ ] **Sponsor Koordinasyonu:** Oylama öncesinde tüm ana sunucularla dostane değişiklikleri son kez teyit etmek.

---

<a id="katki-ve-lisans"></a>
## 🚀 Katkı, Çevrimdışı PDF Kullanımı ve Lisans

### Çevrimdışı Delege Dosyasını A4 PDF Olarak Yazdırma

1. Depodaki [`sct_mun_mit_hazirlik.html`](./sct_mun_mit_hazirlik.html) dosyasını bilgisayarınızda herhangi bir güncel tarayıcıda (Chrome, Edge, Firefox) açın. *(İnternet bağlantısı gerekmez.)*
2. Sayfanın üst çubuğundaki **"PDF Olarak Yazdır (A4)"** düğmesine tıklayın (veya `Ctrl + P` yapın).
3. Yazıcı seçeneği olarak **"PDF olarak kaydet"** seçin, kenar boşluklarını varsayılan bırakın ve **"Arka plan grafikleri"** seçeneğini etkinleştirin.
4. Dosyadaki etkileşimli kontrol listesi tarayıcınızda `localStorage` ile saklanır; işaretlediğiniz kutucuklar sayfa yenilendiğinde korunur.

### Kendi Delegasyonunuza Uyarlama Adımları

1. Bu depoyu **fork** edin veya yerel bilgisayarınıza klonlayın:
   ```bash
   git clone https://github.com/bahattinyunus/sct-mun-mit-delegation.git
   ```
2. [Konferans, Komite ve Gündem Bilgileri](#konferans-bilgileri) tablosunu kendi etkinlik bilgilerinizle güncelleyin.
3. [Üç Temel Politika Sütunu](#politika-sutunlari), [Konuşma Metinleri](#konusma-metinleri) ve [Karar Taslağı Paketi](#karar-taslagi) bölümlerini temsil ettiğiniz ülke veya kurumun resmi pozisyonuna göre düzenleyin.
4. [`assets/mit_mun_zihin_haritasi.svg`](./assets/mit_mun_zihin_haritasi.svg) vektörel şemasını ve [`sct_mun_mit_hazirlik.html`](./sct_mun_mit_hazirlik.html) şablonunu kendi renk ve içeriklerinize uyarlayın.
5. Geliştirme veya düzeltme önerileriniz için Pull Request (PR) açabilir ya da Issue oluşturabilirsiniz.

### Lisans

Bu repository **MIT License** altında açık kaynak olarak paylaşılmaktadır. Detaylar için [`LICENSE`](./LICENSE) dosyasına göz atabilirsiniz.

> [!NOTE]
> Bu depodaki içerikler eğitim ve akademik simülasyon (**Model United Nations**) amaçlıdır; Massachusetts Institute of Technology (MIT)’nin resmi kurumsal beyanı niteliği taşımaz.

---

<div align="center">

**MIT Delegasyonu olarak tüm katılımcılara verimli, saygılı ve bilimsel bir konferans dileriz! 🚀**

</div>

---

<p align="center">
  <em>“İnsan bu dünyaya ilim ve dua vasıtasıyla tekemmül etmek için gelmiştir.”</em><br>
  <sub>— Bediüzzaman Said Nursî</sub>
</p>
