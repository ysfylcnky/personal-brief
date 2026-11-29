# Proje Durumu

**Aktif sprint:** Sprint 4
**Son güncelleme:** 2026-11-29

## Biten sprintler
- **Sprint 0: Kurulum** (2026-11-29). Klasör yapısı, `.venv`, `src/main.py` (Jinja2 ile `site/index.html`), `brief.yml` workflow'u. Sayfa yayında: https://ysfylcnky.github.io/personal-brief/
- **Sprint 1: İlk uçtan uca akış** (2026-11-29). `kaynaklar.yaml`, `src/istek.py` (robots.txt + 2 sn bekleme + User-Agent), `src/toplayicilar/youthall.py`, `data/ilanlar.json` (linke göre tekrar eklemez), sade liste şablonu, cron `0 4 */3 * *`. Youthall'dan 56 ilan yayında.
- **Sprint 2: Tasarım** (2026-11-29). Gazete şablonu: masthead + meta satırı, sayfa içi filtreleyen kategori menüsü, manşet + 3'lü/2'li ızgara, yaklaşan son tarihler, sınav takvimi tablosu, alt bilgi. Düz CSS `templates/style.css`, 900px altında tek sütun.
- **Sprint 3: Filtre ve puanlama** (2026-11-29). `profil.yaml`'a eşik, ağırlıklı anahtar kelimeler, eleme kelimeleri, konumlar ve başlıktan kategori kelimeleri eklendi. `main.py`'de `degerlendir()` kural motoru, süresi geçenleri gizleme, son tarih + puan sıralaması, YENİ etiketi, "N ilan tarandı, M elendi" alt bilgisi. Youthall'ın 56 ilanından 16'sı sayfada.

## Alınan kararlar
- Çalışma yeri: GitHub Actions (3 günde bir 07:00 İstanbul) + GitHub Pages. Bilgisayar kapalıyken de çalışır.
- Yapay zeka puanlaması yok. Kural tabanlı filtre (`profil.yaml`).
- Kapsam dışı: yurt dışı fırsatları, LinkedIn, e-posta/bildirim, başvuru takibi, üyelik.
- Profil: YBS son sınıf (İstanbul Üniversitesi), İstanbul. İlgi alanları: veri (Oracle sertifikası), siber güvenlik (3 Udemy sertifikası), yazılım, ERP (Akar Group ERP stajı). Yüksek lisans planı yok ama ALES takip edilecek.
- Tasarım: "Modern dijital gazete" (referans-2) seçildi, arka plan hafif kırık sarı olacak. Kurallar `docs/TASARIM.md`'de.
- Repo: `ysfylcnky/personal-brief` (public), Pages kaynağı "GitHub Actions".
- Yayın: resmi Pages action'ları (`upload-pages-artifact` + `deploy-pages`), `gh-pages` dalı yok. Build ve deploy ayrı job, çünkü tek job'da deploy yeni yüklenen artifact'ı göremedi.
- Python: Actions'ta 3.12, lokal `.venv` 3.13 (makinede 3.12 yok).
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

## Bilinen sorunlar / yarım işler
- Workflow'daki "ilanlar.json'u commit et" adımının commit + push kısmı Actions'ta henüz denenmedi (ilk elle çalıştırmada yeni ilan yoktu, adım doğru şekilde atlandı). Youthall'a yeni ilan gelen ilk çalıştırmada kontrol edilmeli.
- Sınav takvimi kutusu boş ("Henüz sınav verisi yok"), veri Sprint 4'te.
- Kelime başı eşleşme yanlış pozitif verebilir ("veri" -> "veriyoruz", "SAP" -> "Sapanca"). Örn. Burgan Muhasebe Stajyeri "uzun dönem staj" yüzünden sayfada. Gerekirse `profil.yaml`'dan ayarlanır.
- Youthall başlıkları kurum adı içermiyor ve bazı başlık/özetler "…" ile kesik geliyor; kurum adı künye satırında gösteriliyor.
