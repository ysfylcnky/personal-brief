# Sprintler

## Sprint 0: Kurulum
**Hedef:** Boş proje çalışır halde, GitHub Actions elle tetiklenince Pages'te "merhaba" sayfası yayınlanıyor.
**Görevler:**
- [x] Klasör yapısı: `src/`, `templates/`, `data/`, `site/` (çıktı), `requirements.txt`, `.gitignore`, kısa `README.md`
- [x] Python sanal ortamı ve paketler (requests, beautifulsoup4, pyyaml, jinja2)
- [x] `src/main.py`: Jinja2 ile `site/index.html` içine "Personal Brief - merhaba" yazan en basit akış
- [x] `.github/workflows/brief.yml`: `workflow_dispatch` ile çalışır, `main.py`'yi koşar, `site/` klasörünü GitHub Pages'e yayınlar
- [x] GitHub reposunu ve Pages ayarını kurmak için bana adım adım talimat ver
**Bitti sayılır:**
- [x] Lokalde `python src/main.py` çalışınca `site/index.html` oluşuyor
- [x] Actions elle tetiklenince Pages linkinde sayfa görünüyor

## Sprint 1: İlk uçtan uca akış
**Hedef:** Tek kaynaktan (Youthall) ilanlar çekiliyor, kaydediliyor, sade bir sayfaya basılıyor ve 3 günde bir otomatik yayınlanıyor.
**Görevler:**
- [x] İlan veri modeli: id, başlık, kurum, kategori, özet, link, son tarih, kaynak, ilk görülme tarihi
- [x] `kaynaklar.yaml` ve ilk toplayıcı: Youthall (önce sitenin yapısını incele, RSS/JSON var mı bak)
- [x] `data/ilanlar.json`: yeni ilanları ekle, aynı linki ikinci kez ekleme
- [x] Ham listeyi basit HTML'e bas (tasarım henüz önemli değil, link çalışsın)
- [x] Workflow'a cron ekle (3 günde bir 07:00 İstanbul = 04:00 UTC). Çalışma sonunda güncellenen `ilanlar.json` repoya commit edilsin
**Bitti sayılır:**
- [x] Sayfada gerçek Youthall ilanları ve çalışan linkleri görünüyor
- [x] İkinci çalıştırmada aynı ilanlar tekrar eklenmiyor
- [x] Cron tanımlı, elle tetikleme de çalışıyor

## Sprint 2: Tasarım
**Hedef:** `docs/TASARIM.md` kurallarına uyan, gazete görünümlü, linkli ve mobil uyumlu nihai şablon.
**Görevler:**
- [x] `docs/TASARIM.md` dosyasını ve seçilen referans görseli (`referans-2-...-SECILEN.png`) incele
- [x] Masthead, meta satırı ve kategori menüsü (menü sayfa içinde filtreler, birkaç satır JS yeterli)
- [x] Sol bölüm: manşet + haber ızgarası. Sağ bölüm: yaklaşan son tarihler + sınav takvimi tablosu
- [x] Alt bilgi satırı (taranan kaynak / elenen ilan) ve mobil görünüm (tek sütun)
- [x] Ekran görüntüsünü referansla yan yana koyup farkları bana raporla
**Bitti sayılır:**
- [x] Sayfa referans görselin modern hali gibi görünüyor, "Asla olmayacaklar" listesinden hiçbir şey yok
- [x] Her ilanda tıklanabilir başvuru linki var
- [x] Telefonda düzgün okunuyor

## Sprint 3: Filtre ve puanlama
**Hedef:** Sadece bana uygun ilanlar, en uygundan ve en acilden başlayarak gösteriliyor.
**Görevler:**
- [x] `profil.yaml`: ağırlıklı anahtar kelimeler (veri, SQL, Oracle, siber güvenlik, ERP, SAP, yazılım, iş analisti, yeni mezun, uzun dönem staj, MT…), eleme kelimeleri (kıdemli, senior, 3+ yıl…), konum (İstanbul / uzaktan / hibrit)
- [x] Kural motoru: puan hesapla, eşik altını ve elenenleri çıkar
- [x] Kategori atama (İş & MT / Staj / Burs / Sınav) ve sıralama (son tarih, puan)
- [x] "YENİ" etiketi: son çalıştırmadan beri ilk kez görülenler. Son tarihi geçenleri gizle
- [x] Sayfanın altına "N ilan tarandı, M elendi" satırı
**Bitti sayılır:**
- [x] Senior ve İstanbul dışı ilanlar sayfada yok
- [x] Kuralları `profil.yaml`'dan değiştirince sonuç değişiyor
- [x] YENİ etiketi doğru çalışıyor

## Sprint 4: Kaynakları genişletme
**Hedef:** Kamu, sınav, burs ve hedef şirket kaynakları eklenmiş durumda.
**Görevler:**
- [x] Kariyer Kapısı (kamu stajı ve ilanları) ve İBB (kariyer + burs duyuruları) — İBB çekilemedi, alternatif yok; bırakıldı (bkz. DURUM)
- [x] ÖSYM sınav takvimi: ALES ve YDS başvuru tarihleri "Sınav Takvimi" kutusunda
- [x] TÜBİTAK BİDEB burs duyuruları
- [x] Hedef şirketler (THY, Vodafone, Mercedes-Benz Türk): her biri için çekilebilir mi incele. JS ağırlıklıysa atla ve `docs/DURUM.md`'ye not düş
- [x] Toptalent / Anbean / Coderspace'ten en az biri
**Bitti sayılır:**
- [x] En az 6 kaynak `kaynaklar.yaml`'da ve çalışıyor
- [x] Sınav takvimi sayfada görünüyor
- [x] Farklı kaynaklardan gelen aynı ilan tek kez görünüyor

## Sprint 5: Dayanıklılık ve son dokunuş
**Hedef:** Sistem aylarca bakım istemeden çalışıyor, sorun olursa sayfada görünüyor.
**Görevler:**
- [x] Her kaynağı try/except ile sar, hata olsa da devam et
- [x] Alt bilgide "kaynak durumu": hangi kaynak çalıştı, hangisi hata verdi, kaç ilan getirdi
- [x] Bir kaynak arka arkaya 2 çalıştırmada 0 ilan getirirse sayfada uyarı göster (site yapısı değişmiş olabilir)
- [x] `ilanlar.json` büyümesin: 60 günden eski ve süresi geçmiş ilanları temizle
- [x] README: yeni kaynak ekleme ve profil düzenleme rehberi
**Bitti sayılır:**
- [x] Bir kaynağın URL'sini bilerek bozunca diğerleri çalışıyor ve sayfada uyarı çıkıyor
- [x] README'yi okuyan biri yeni kaynak ekleyebiliyor
