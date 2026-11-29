# Personal Brief

Kişisel fırsat gazetesi. Staj, iş/MT, burs ve sınav fırsatlarını belirlenen kaynaklardan toplar, profile göre eler ve GitHub Pages'te statik bir sayfa olarak yayınlar. GitHub Actions ile 3 günde bir çalışır.

## Lokalde çalıştırma

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/main.py
```

Çıktı: `site/index.html`

## Nasıl çalışır

1. `kaynaklar.yaml`'daki her kaynak için `src/toplayicilar/` altındaki toplayıcı çağrılır.
2. Yeni ilanlar `data/ilanlar.json`'a eklenir. Aynı link ya da aynı kurum + başlık ikinci kez eklenmez.
3. İlanlar `profil.yaml`'daki kurallara göre elenir ve puanlanır. Kalanlar `templates/index.html` şablonuyla sayfaya basılır.
4. Workflow `data/` klasöründeki değişiklikleri repoya geri commit eder ve siteyi yayınlar.

## Yeni kaynak ekleme

**1. `kaynaklar.yaml`'a kayıt ekle:**

```yaml
- ad: Örnek Kariyer          # sayfada ve alt bilgide görünen ad
  toplayici: ornek           # src/toplayicilar/ornek.py
  url: https://ornek.com/ilanlar
```

Toplayıcının ihtiyaç duyduğu başka alanlar da eklenebilir (örn. TÜBİTAK'taki `sayfa: 2`). Toplayıcı bunları `kaynak["sayfa"]` diye okur.

**2. Sitenin yapısını incele.** Önce RSS ya da JSON var mı bak, yoksa HTML'i oku. Liste JavaScript ile yükleniyorsa sayfanın kendi kullandığı JSON adresi robots.txt'te izinliyse o kullanılabilir. Giriş isteyen siteler ve LinkedIn kullanılmaz.

**3. `src/toplayicilar/ornek.py` dosyasını yaz.** Dosyada `topla(kaynak)` fonksiyonu olmalı ve ilan listesi döndürmeli. Sayfayı mutlaka `istek.getir()` ile çek; bu fonksiyon robots.txt'e uyar, istekler arasında bekler ve User-Agent gönderir. En kısa örnek `kariyerkapisi.py`:

```python
from istek import getir

def topla(kaynak):
    ilanlar = []
    # getir(kaynak["url"]) bayt döndürür; BeautifulSoup, json ya da xml ile ayrıştır
    ...
    ilanlar.append({
        "baslik": "Uzun Dönem Veri Stajyeri",
        "kurum": "Örnek A.Ş.",
        "kategori": "Staj",           # sitenin kendi etiketi, yoksa None
        "ozet": "1-2 cümle",          # yoksa None
        "link": "https://...",        # zorunlu, linksiz ilan atılır
        "son_tarih": "2026-12-31",    # YYYY-AA-GG, yoksa None
        "konum": "İstanbul",          # yoksa None
    })
    return ilanlar
```

`kaynak`, `id` ve `ilk_gorulme` alanlarını `main.py` kendisi ekler.

**4. Kategoriyi eşle.** Sitenin ham etiketi (`kategori`) `profil.yaml` içindeki `kategoriler` listesinde yoksa ve başlıkta "staj", "burs" gibi bir kategori kelimesi de geçmiyorsa ilan elenir. Yeni etiketleri oraya ekle:

```yaml
kategoriler:
  Kısa Dönem Staj: Staj
```

**5. Dene.** `python src/main.py` çalıştır. Logda `Örnek Kariyer: N ilan geldi` satırını, sayfanın altında da kaynak durumunu kontrol et.

Bir kaynak hata verirse çalışma durmaz; o kaynak alt bilgide "hata" olarak görünür. Bir kaynak üst üste 2 çalıştırmada 0 ilan getirirse (hata da 0 sayılır) sayfanın üstünde uyarı çıkar. Bu genelde sitenin adresinin ya da HTML yapısının değiştiği anlamına gelir: toplayıcıyı siteye göre güncelle. Sayaçlar `data/kaynak_durumu.json`'da tutulur.

Bir kaynağı kaldırmak için kaydını `kaynaklar.yaml`'dan silmek yeterli.

## Profil düzenleme (`profil.yaml`)

Kurallar kodda değil bu dosyada. Değiştirip `python src/main.py` çalıştırınca sonuç hemen değişir.

Kelimeler ilanın başlık ve özetinde aranır. Büyük/küçük harf ve ı/i farkı gözetilmez, eşleşme kelime başında aranır: "veri" kelimesi "verileri" ile de eşleşir.

| Alan | Ne işe yarar |
|---|---|
| `esik` | Puanı bunun altında kalan ilan sayfaya basılmaz. |
| `anahtar_kelimeler` | `kelime: puan`. İlanın puanı içinde geçen kelimelerin puanlarının toplamıdır. Puan sıralamayı da etkiler. |
| `eleme_kelimeleri` | Bunlardan biri geçen ilan puanına bakılmadan elenir (senior, kıdemli…). |
| `konumlar` | İlanın konumu bunlardan birini içermiyorsa ilan elenir. Konumu boş ilan kalır. |
| `kategori_kelimeleri` | Menü kategorisini başlıktan bulur. Yukarıdaki satır önce denenir. |
| `kategoriler` | Kaynağın ham etiketini menü kategorisine çevirir (İş & MT, Staj, Burs, Sınav). |
| `esiksiz_kategoriler` | Bu kategoriler puana bakılmadan gösterilir; eleme ve konum kuralları yine geçerlidir. |

Kuralların uygulanma sırası: eleme kelimesi → konum → kategori → eşik.

## Bakım

- Süresi geçen ilan sayfada gösterilmez.
- `ilanlar.json` 60 günden eski ve süresi geçmiş ilanları her çalıştırmada siler. Son tarihi olmayan ilanlar, 60 günden eskiyse ve kaynağı artık listelemiyorsa silinir.
- Elle tetikleme: GitHub'da Actions → Brief → Run workflow.
