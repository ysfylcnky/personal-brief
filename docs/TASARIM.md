# Tasarım Kuralları

Bu sayfa asla "cafcaflı AI sitesi" gibi görünmeyecek. Hedeflenen his: **modern bir gazetenin ön sayfası.** Klasik gazete ruhu korunacak ama dijital ve tıklanabilir olacak.

## Referans
- **SEÇİLEN: `tasarim/referans-2-modern-dijital-gazete-SECILEN.png`**. Asıl hedef bu. Yerleşimi birebir izle:
  - Ortada serif "Personal Brief" logosu, altında ince çizgiler arasında tek satır meta: tarih · sayı · yeni fırsat sayısı · son güncelleme.
  - Altında yatay metin menü: Tümü | İş & MT | Staj | Burs | Sınav. Aktif olan kırmızı ve altı çizili.
  - Sol (yaklaşık 2/3): büyük serif manşet, özet, "Son başvuru · N gün kaldı", altı çizili kırmızı "Başvuru sayfasına git →" linki. Altında ince çizgilerle ayrılmış 3'lü ve 2'li haber ızgarası. Her haberde başlık, özet, "Kaynak · Son başvuru", "Başvur →".
  - Sağ (yaklaşık 1/3), ince dikey çizgiyle ayrılmış: "Yaklaşan Son Tarihler" listesi (sağda "N gün kaldı", en yakını kırmızı) ve altında "Sınav Takvimi" tablosu (Sınav / Başvuru Tarihi / Sınav Tarihi) ile "ÖSYM'de aç →" linki.
- **Tek fark:** arka plan referanstaki gibi düz beyaz değil, **hafif kırık sarı gazete kâğıdı tonu** olacak (aşağıdaki renklere bak).
- `tasarim/referans-1-klasik-gazete.png`: ilk deneme, sadece kâğıt hissi için ilham. Eskitilmiş, lekeli dokusu ve linksiz yapısı istenmiyor.

## Renkler
- Arka plan: hafif kırık sarı, `#F8F3E6` civarı (düz renk, doku/leke/eskitme efekti yok).
- Metin: `#1A1A1A` (tam siyaha yakın mürekkep). İkincil metin: `#555`.
- Vurgu: koyu kırmızı `#A11D1D` civarı.
- Çizgiler: `#1A1A1A` (ince) ve `#CFC8B8` (çok ince ayırıcılar).

## Olacaklar
- Hafif kırık sarı kâğıt arka plan, siyah mürekkep metin.
- Tek vurgu rengi: koyu kırmızı. Sadece "YENİ" işaretleri, yaklaşan son tarihler ve linkler için kullanılır.
- Başlıklar serif (Playfair Display / Source Serif gibi). Meta bilgi ve linkler temiz sans-serif.
- Masthead: "Personal Brief", tarih, sayı no, "Bu sayıda N yeni fırsat", son güncelleme saati.
- Çok sütunlu ızgara, ince ayırıcı çizgiler, manşet ve kısa haber hiyerarşisi.
- Her fırsatta: başlık, 1-2 satır özet, kaynak, son başvuru tarihi (varsa "N gün kaldı"), **tıklanabilir başvuru linki** ("Başvur →").
- Bölümler: İş & MT · Staj · Burs · Sınav Takvimi.
- "Yaklaşan son tarihler" listesi.
- Sayfanın altında küçük gri satır: taranan kaynak sayısı, elenen ilan sayısı, kaynak durumu.
- Mobilde tek sütuna düzgün iner.

## Asla olmayacaklar
- Gradyan, mor/neon renkler, parlama efektleri.
- Gölgeli, yuvarlak köşeli kart yığınları.
- Emoji, ikon setleri, ✨, "AI-powered" rozetleri.
- Hero bölümü, fotoğraf, illüstrasyon, animasyon, glassmorphism.
- Dolgulu büyük butonlar, SaaS dashboard görünümü.
- CSS framework (Tailwind, Bootstrap vb.). Düz, kısa bir CSS dosyası yeterli.
