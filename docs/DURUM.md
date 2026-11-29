# Proje Durumu

**Aktif sprint:** Sprint 2
**Son güncelleme:** 2026-11-29

## Biten sprintler
- **Sprint 0: Kurulum** (2026-11-29). Klasör yapısı, `.venv`, `src/main.py` (Jinja2 ile `site/index.html`), `brief.yml` workflow'u. Sayfa yayında: https://ysfylcnky.github.io/personal-brief/
- **Sprint 1: İlk uçtan uca akış** (2026-11-29). `kaynaklar.yaml`, `src/istek.py` (robots.txt + 2 sn bekleme + User-Agent), `src/toplayicilar/youthall.py`, `data/ilanlar.json` (linke göre tekrar eklemez), sade liste şablonu, cron `0 4 */3 * *`. Youthall'dan 56 ilan yayında.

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
- Youthall yetenek programları (sürekli açık sayfalar) tutuluyor. Kategori/son tarih/konum boş, kategori ataması Sprint 3'te.
- Workflow `ilanlar.json` değiştiyse `github-actions[bot]` olarak commit + push eder (`contents: write`).
- Cron `*/3` ayın gününe göre sayar, ay geçişinde aralık 1-2 gün kayabilir. Basitlik için kabul edildi.

## Bilinen sorunlar / yarım işler
- Workflow'daki "ilanlar.json'u commit et" adımının commit + push kısmı Actions'ta henüz denenmedi (ilk elle çalıştırmada yeni ilan yoktu, adım doğru şekilde atlandı). Youthall'a yeni ilan gelen ilk çalıştırmada kontrol edilmeli.
