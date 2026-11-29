# Personal Brief

Kişisel fırsat gazetesi. 3 günde bir kendiliğinden çalışır. Staj, iş/MT, burs ve sınav fırsatlarını belirlenen kaynaklardan toplar, profilime uymayanları kural tabanlı olarak eler. Kalanları gazete sayfası gibi bir statik siteye basar ve GitHub Pages'te yayınlar.

## Teknoloji
- Python 3.13
- requests + BeautifulSoup (sayfa çekme), feedparser (RSS varsa)
- PyYAML: `profil.yaml` (puanlama kuralları) ve `kaynaklar.yaml` (kaynak listesi)
- Jinja2: HTML şablonu, düz CSS (framework yok, JS minimum)
- `data/ilanlar.json`: görülen ilanlar (veritabanı yok)
- GitHub Actions: 3 günde bir 07:00 (İstanbul) ve elle tetikleme
- GitHub Pages: yayın

## Çalışma şekli
- Proje sprint sprint geliştirilir. Plan: `docs/SPRINTLER.md`, ilerleme: `docs/DURUM.md`.
- Sprint başlatma: `/sprint N`, sprint bitirme: `/sprint-bitir`.
- Kod yazarken her zaman `sade-kod` skill'ine uy.
- Tasarımla ilgili her işten önce `docs/TASARIM.md` dosyasını oku ve kurallarına uy.

## Proje kuralları
- Kaynaklar koda gömülmez. Yeni kaynak eklemek `kaynaklar.yaml` dosyasına kayıt eklemek olmalı.
- Puanlama ve eleme kuralları koda gömülmez, `profil.yaml` dosyasından okunur.
- Yapay zeka/LLM API kullanılmaz. Puanlama kural tabanlıdır.
- Bir kaynağın hata vermesi tüm çalışmayı durdurmaz. Hata loglanır, diğer kaynaklarla devam edilir.
- Siteleri nazik kaz: istekler arasında bekleme koy, düzgün bir User-Agent gönder, robots.txt'e uy. LinkedIn kazınmaz.
- Her ilanda başvuru/ilan linki olmalı. Linki olmayan ilan sayfaya basılmaz.

## Kurallar
- Benimle Türkçe konuş.
- Sadece aktif sprintin görevlerini yap, sonraki sprinte kendiliğinden geçme.
- Commit ve push'u sadece ben onaylayınca at.
- Commit mesajlarına Co-Authored-By satırı veya Claude imzası ekleme.
- Yeni paket eklemeden önce bana sor.
