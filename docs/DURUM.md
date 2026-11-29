# Proje Durumu

**Aktif sprint:** Yok, plandaki tüm sprintler (0-5) bitti. Proje kapandı.
**Son güncelleme:** 2026-11-29

## Biten sprintler
- **Sprint 0: Kurulum** (2026-11-29). Klasör yapısı, `.venv`, `src/main.py` (Jinja2 ile `site/index.html`), `brief.yml` workflow'u. Sayfa yayında: https://ysfylcnky.github.io/personal-brief/
- **Sprint 1: İlk uçtan uca akış** (2026-11-29). `kaynaklar.yaml`, `src/istek.py` (robots.txt + 2 sn bekleme + User-Agent), `src/toplayicilar/youthall.py`, `data/ilanlar.json` (linke göre tekrar eklemez), sade liste şablonu, cron `0 4 */3 * *`. Youthall'dan 56 ilan yayında.
- **Sprint 2: Tasarım** (2026-11-29). Gazete şablonu: masthead + meta satırı, sayfa içi filtreleyen kategori menüsü, manşet + 3'lü/2'li ızgara, yaklaşan son tarihler, sınav takvimi tablosu, alt bilgi. Düz CSS `templates/style.css`, 900px altında tek sütun.
- **Sprint 3: Filtre ve puanlama** (2026-11-29). `profil.yaml`'a eşik, ağırlıklı anahtar kelimeler, eleme kelimeleri, konumlar ve başlıktan kategori kelimeleri eklendi. `main.py`'de `degerlendir()` kural motoru, süresi geçenleri gizleme, son tarih + puan sıralaması, YENİ etiketi, "N ilan tarandı, M elendi" alt bilgisi. Youthall'ın 56 ilanından 16'sı sayfada.
- **Sprint 4: Kaynakları genişletme** (2026-11-29). 5 yeni toplayıcı: Anbean (HTML), Kariyer Kapısı (RSS), Vodafone (Eightfold JSON), TÜBİTAK (duyuru listesi), ÖSYM (sınav takvimi tablosu, ALES + YDS). Sınav takvimi kutusu dolu, kaynaklar arası tekrar kontrolü eklendi. 6 kaynak, sayfada 33 ilan (İş & MT 16, Staj 9, Sınav 5, Burs 3).
- **Sprint 5: Dayanıklılık ve son dokunuş** (2026-11-29). Alt bilgide kaynak durumu (kaynak başına ilan sayısı ya da "hata"), üst üste 2+ çalıştırmada 0 ilan getiren kaynak için meta satırının altında uyarı, `ilanlar.json` temizliği (60 gün + süresi geçmiş), README'de yeni kaynak ekleme ve `profil.yaml` rehberi. Anbean URL'si bozularak test edildi: diğer kaynaklar çalıştı, uyarı çıktı. Actions'ta bot commit + push adımı ilk kez denendi ve çalıştı. Python 3.13'e geçildi (Vodafone robots.txt), son Actions çalıştırmasında 6 kaynağın hepsi çalıştı.

## Alınan kararlar
- Çalışma yeri: GitHub Actions (3 günde bir 07:00 İstanbul) + GitHub Pages. Bilgisayar kapalıyken de çalışır.
- Yapay zeka puanlaması yok. Kural tabanlı filtre (`profil.yaml`).
- Kapsam dışı: yurt dışı fırsatları, LinkedIn, e-posta/bildirim, başvuru takibi, üyelik.
- Profil: YBS son sınıf (İstanbul Üniversitesi), İstanbul. İlgi alanları: veri (Oracle sertifikası), siber güvenlik (3 Udemy sertifikası), yazılım, ERP (Akar Group ERP stajı). Yüksek lisans planı yok ama ALES takip edilecek.
- Tasarım: "Modern dijital gazete" (referans-2) seçildi, arka plan hafif kırık sarı olacak. Kurallar `docs/TASARIM.md`'de.
- Repo: `ysfylcnky/personal-brief` (public), Pages kaynağı "GitHub Actions".
- Yayın: resmi Pages action'ları (`upload-pages-artifact` + `deploy-pages`), `gh-pages` dalı yok. Build ve deploy ayrı job, çünkü tek job'da deploy yeni yüklenen artifact'ı göremedi.
- Python: Actions ve lokal `.venv` 3.13. 3.12 robots.txt'te ilk eşleşen kurala bakıyor ve Vodafone'un `Disallow: /` + `Allow: /api/pcsx` kuralını yasak sayıyordu; 3.13 standarttaki (RFC 9309) en uzun eşleşmeye uyuyor.
- `requirements.txt` sadece doğrudan kullanılan paketleri sabit sürümle tutar (requests, beautifulsoup4, PyYAML, Jinja2).
- `site/` üretilen çıktı, repoya girmez (`.gitignore`).
- Toplayıcılar `src/toplayicilar/<ad>.py` içinde, her biri `topla(kaynak)` fonksiyonu sunar. `kaynaklar.yaml`'daki `toplayici` alanı dosya adını verir. Sayfa çekmek için hep `istek.getir()` kullanılır.
- İlan alanları: id (linkin sha1'inin ilk 12 karakteri), baslik, kurum, kategori, ozet, link, son_tarih (`YYYY-AA-GG`), konum, kaynak, ilk_gorulme. `konum` Sprint 3'teki şehir filtresi için plana eklendi.
- Youthall: RSS/JSON yok, liste sunucu tarafında HTML olarak geliyor. Her sayfada tekrar eden 6 "öne çıkan" kart var, yeni link gelmeyince sayfalama durur.
- Youthall yetenek programları (sürekli açık sayfalar) tutuluyor. Son tarih/konum boş; kategoriyi başlıktan alırlar, konumsuz oldukları için konum filtresine takılmazlar.
- Workflow `ilanlar.json` değiştiyse `github-actions[bot]` olarak commit + push eder (`contents: write`).
- Cron `*/3` ayın gününe göre sayar, ay geçişinde aralık 1-2 gün kayabilir. Basitlik için kabul edildi.
- Filtre (`profil.yaml`, `main.py` `degerlendir()`): kelimeler başlık + özette, büyük/küçük harf ve ı/i farkı gözetmeden, kelime başında aranır (Türkçe ekler için). Sıra: eleme kelimesi varsa ele → konum `konumlar`'dan birini içermiyorsa ele (konumsuz kalır) → kategori önce başlıktaki `kategori_kelimeleri`'nden, yoksa ham etiketten (`kategoriler`); bulunamazsa ele → puan `esik`'in altındaysa ele.
- Eşik 2 ("orta"): ilgi alanı kelimeleri 3 puan, yeni mezun/MT/uzun dönem 2 puan. staj/intern puan getirmez (kategori zaten söylüyor, İngilizce başlık + Türkçe özette çift sayılıyordu). Genel `tech`/`teknoloji` çıkarıldı, `altyapı` 1 (şirket tanıtımlarında çok geçiyor).
- Kategorisi bulunamayan (Gönüllü, Proje Bazlı, Dönemsel…) ve engelli bireylere özel programlar elenir (kullanıcı kararı).
- Puan ve menü kategorisi JSON'a yazılmaz, her çalıştırmada `profil.yaml`'dan hesaplanır; kural değişince sonuç hemen değişir.
- Fontlar Google Fonts'tan: başlık Playfair Display, metin Source Serif 4, meta/link sistem sans-serif.
- Sayı no: 2026-11-29'dan beri geçen gün // 3 + 1. YENİ etiketi ve yeni fırsat sayısı: `ilk_gorulme` bu çalıştırmanın günü olan, sayfada gösterilen ilanlar.
- Saat/tarih İstanbul için sabit UTC+3 (`zoneinfo` Windows'ta `tzdata` paketi istediği için).
- Süresi geçen ilan sayfaya basılmaz (JSON'da kalır). Sıralama: son tarih, aynı günde yüksek puan önce, son tarihsizler en sonda. Manşet listenin ilki.
- Alt bilgi: tarandı = süresi geçmemiş ilan sayısı, elendi = bunlardan sayfaya çıkmayanlar.
- CSS `templates/style.css`'te, `main.py` onu `site/`'a kopyalar. Izgara ritmi `:nth-child(... of :not([hidden]))` ile filtrede de korunur.
- Mobilde sağ sütun (yaklaşan son tarihler + sınav takvimi) en üstte.
- Tekrar kontrolü: link aynıysa ya da `anahtar()` aynıysa (kurumun ilk kelimesi + kurum adı atılmış başlığın harf/rakamları) ilan eklenmez. Kurum adı kaynağa göre değişiyor ("Vodafone" / "Vodafone Holding A.Ş") ve bazen başlıkta geçiyor.
- RSS için `feedparser` eklenmedi, standart kütüphanedeki `xml.etree` yeterli.
- Site JS ile çalışıyorsa ama sayfanın kendi kullandığı JSON uç noktası robots.txt'te izinliyse o okunur (Vodafone `/api/pcsx/search`). Giriş isteyen API'ler ve kaynak koddaki gömülü şifreler kullanılmaz.
- Vodafone: URL'de sitenin kendi kıdem filtresi (`filter_seniority=0&filter_seniority=1` = Intern + Entry). Kurum "Vodafone", ham kategori "Tam Zamanlı".
- Anbean: kartlarda son tarihin yılı yok; liste son tarihe göre azalan sıralı olduğu için yıl sıradan çıkarılır. Süresi geçmiş kart gelince sayfalama durur.
- TÜBİTAK: sitenin "Burs" filtresi 2024'ten beri kullanılmıyor; genel duyuru listesinin ilk 2 sayfası okunur, burslar başlıktaki "burs" ile Burs kategorisine girer, diğer duyurular kategorisiz kalıp elenir.
- ÖSYM: ALES/YDS'nin her dönemi "Sınav" kategorisinde ilan olarak tutulur (`basvuru_baslangic`, `sinav_tarihi` ek alanları). Link sınav grubu sayfası + `#dönem` (dönemleri ayırmak için). Takvim kutusu sınav günü gelmemiş dönemleri gösterir; başvurusu açık olanlar ızgarada da çıkar.
- `profil.yaml`: `esiksiz_kategoriler: [Burs, Sınav]` puana bakmadan gösterilir. Burs, kategori kelimelerinde Staj'ın önünde. Eklenenler: `bilişim`, kamu kariyer meslekleri (`uzman/müfettiş/denetçi yardımcı`), eleme `doktora`, `yurt dışı`, `sonuçları açıklandı`, `güvenlik görevlisi`.
- İBB, THY, Mercedes-Benz Türk eklenmedi (aşağıda nedenleri). İBB için Kariyer Kapısı kurum filtresi ve site haritası da denendi; İBB orada yok.

- Kaynak durumu: hata veren kaynak atlanmaz, durum listesine "hata" olarak girer. Üst üste 0 ilan sayacı `data/kaynak_durumu.json`'da tutulur (hata da 0 sayılır), workflow `ilanlar.json` ile birlikte commit eder. `kaynaklar.yaml`'dan silinen kaynağın sayacı kendiliğinden düşer.
- Uyarı satırı meta satırının altında, koyu mürekkep renginde (kırmızı YENİ/son tarih/linklere ayrılmış). Metin gerçek sayıyı yazar ("son N çalıştırmada").
- Temizlik (`main.py` `kalsin()`): `ilk_gorulme` 60 günden yeni olan ve sınav günü gelmemiş ilanlar kalır. Son tarihli ilan son tarihi geçmişse silinir. Son tarihsiz ilan, kaynağı bu çalıştırmada hata vermediği halde artık getirmiyorsa silinir (hâlâ listelenen silinseydi geri eklenip YENİ görünürdü; kaynağı hata verdiyse dokunulmaz). Kullanıcı kararı.

## Bilinen sorunlar / yarım işler
- Sprint 4'te eklenemeyen kaynaklar:
  - **THY** (takeoff.turkishairlines.com): ilan listesi JS ile yükleniyor, HTML'de veri yok. Atlandı.
  - **Mercedes-Benz Türk** (Daimler Truck, jobsearch.daimlertruck.com): sonuçlar JS ile yükleniyor. Atlandı.
  - **İBB kariyer** (kariyer.ibb.istanbul): React uygulaması, veri API'si (api2.ibb.istanbul) giriş istiyor (401). Sitenin JS dosyasında gömülü bir kullanıcı adı/şifre var ama kullanılmadı. **İBB duyuru/burs** (ibb.istanbul): veri `/_nuxt/` altından yükleniyor, robots.txt `/_nuxt`'u yasaklıyor. Atlandı.
  - **Kamu stajı**: Kariyer Kapısı RSS'inde staj ilan türü yok, Ulusal Staj Programı giriş istiyor. Kariyer Kapısı'ndan sadece kamu iş ilanları geliyor.
  - Toptalent ve Coderspace denenmedi (Anbean yeterliydi). Coderspace ağırlıklı etkinlik/hackathon listesi.
- Kariyer Kapısı RSS'inde son tarih ve konum yok (sadece son ~29 ilan). İstanbul dışı kamu ilanları da sayfaya çıkıyor, süreleri bilinmiyor.
- ÖSYM bir dönemin tarihini sonradan değiştirirse güncellenmez (ilanlar linke göre bir kez kaydediliyor).
- Son tarihi olmayan ilanlar (TÜBİTAK, Kariyer Kapısı, Vodafone, Youthall programları) kaynak listelediği sürece sayfada kalır; ancak kaynaktan düşüp 60 günü geçince JSON'dan silinir.
- ÖSYM, Actions'taki ilk denemede bağlantı zaman aşımına düştü (30 sn), sonraki çalıştırmada çalıştı. Tekrarlarsa alt bilgide "hata" ve 2. seferde uyarı olarak görünür; sürekli olursa ÖSYM yurt dışı IP'lerini engelliyor olabilir.
- Kelime başı eşleşme yanlış pozitif verebilir ("veri" -> "veriyoruz", "SAP" -> "Sapanca"). Örn. Burgan Muhasebe Stajyeri "uzun dönem staj" yüzünden sayfada. Gerekirse `profil.yaml`'dan ayarlanır.
- Youthall başlıkları kurum adı içermiyor ve bazı başlık/özetler "…" ile kesik geliyor; kurum adı künye satırında gösteriliyor.
