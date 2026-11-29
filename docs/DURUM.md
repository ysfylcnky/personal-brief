# Proje Durumu

**Aktif sprint:** Sprint 1
**Son güncelleme:** 2026-11-29

## Biten sprintler
- **Sprint 0: Kurulum** (2026-11-29). Klasör yapısı, `.venv`, `src/main.py` (Jinja2 ile `site/index.html`), `brief.yml` workflow'u. Sayfa yayında: https://ysfylcnky.github.io/personal-brief/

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

## Bilinen sorunlar / yarım işler
-
