import hashlib
import importlib
import json
import logging
import re
import shutil
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

KOK = Path(__file__).resolve().parent.parent
ILANLAR = KOK / "data" / "ilanlar.json"
DURUM = KOK / "data" / "kaynak_durumu.json"
ILK_SAYI = date(2026, 11, 29)
AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran",
         "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

# İstanbul 2016'dan beri sabit UTC+3; zoneinfo Windows'ta ek paket (tzdata) istiyor.
simdi = datetime.now(timezone(timedelta(hours=3)))
bugun = simdi.date().isoformat()

kaynaklar = yaml.safe_load((KOK / "kaynaklar.yaml").read_text(encoding="utf-8"))
profil = yaml.safe_load((KOK / "profil.yaml").read_text(encoding="utf-8"))
ilanlar = json.loads(ILANLAR.read_text(encoding="utf-8")) if ILANLAR.exists() else []


def sade(s):
    # "İ".lower() noktalı iki karakter verir; "ı"/"i" ayrımı da büyük harfli ve İngilizce
    # metinlerde tutarsız. İkisini aynı harf sayarak "INTERNSHIP", "YAZILIM" da eşleşir.
    return s.replace("İ", "i").lower().replace("ı", "i")


def anahtar(ilan):
    """Farklı kaynaklardaki aynı ilanı yakalar. Kurum adı kaynağa göre değişiyor
    ("Vodafone" / "Vodafone Holding A.Ş") ve bazen başlıkta da geçiyor; bu yüzden kurumun
    ilk kelimesi ile kurum adı atılmış başlığın harf/rakamları karşılaştırılır."""
    kurum = (sade(ilan["kurum"] or "").split() or [""])[0]
    return kurum, re.sub(r"\W", "", sade(ilan["baslik"]).replace(kurum, ""))


gorulen = {i["link"] for i in ilanlar} | {anahtar(i) for i in ilanlar}
gelen = set()  # bu çalıştırmada kaynakların getirdiği link ve anahtarlar
durumlar = []  # alt bilgideki kaynak durumu
# Kaynak kaç çalıştırmadır üst üste 0 ilan getirdi; sonraki çalıştırmaya kadar saklanır.
eski_sifirlar = json.loads(DURUM.read_text(encoding="utf-8")) if DURUM.exists() else {}
sifirlar = {}

for kaynak in kaynaklar:
    ad = kaynak["ad"]
    hata = False
    try:
        gelenler = importlib.import_module(f"toplayicilar.{kaynak['toplayici']}").topla(kaynak)
    except Exception:
        logging.exception("%s hata verdi, atlaniyor", ad)
        gelenler, hata = [], True
    durumlar.append({"ad": ad, "sayi": len(gelenler), "hata": hata})
    sifirlar[ad] = 0 if gelenler else eski_sifirlar.get(ad, 0) + 1

    yeni = 0
    for ilan in gelenler:
        if not ilan.get("link"):
            continue
        gelen |= {ilan["link"], anahtar(ilan)}
        if ilan["link"] in gorulen or anahtar(ilan) in gorulen:
            continue
        ilanlar.append({
            "id": hashlib.sha1(ilan["link"].encode()).hexdigest()[:12],
            **ilan,
            "kaynak": kaynak["ad"],
            "ilk_gorulme": bugun,
        })
        gorulen |= {ilan["link"], anahtar(ilan)}
        yeni += 1
    logging.info("%s: %d ilan geldi, %d yeni", ad, len(gelenler), yeni)

hatalilar = {d["ad"] for d in durumlar if d["hata"]}
sinir = (date.fromisoformat(bugun) - timedelta(days=60)).isoformat()


def kalsin(i):
    """60 günden eski ve süresi geçmiş ilanları JSON'dan atar."""
    if i["ilk_gorulme"] >= sinir or (i.get("sinav_tarihi") or "") >= bugun:
        return True
    if i["son_tarih"]:
        return i["son_tarih"] >= bugun
    # Son tarihsiz ilan kaynak hâlâ listeliyorsa kalır; silinse geri eklenip YENİ görünürdü.
    return i["kaynak"] in hatalilar or i["link"] in gelen or anahtar(i) in gelen


ilanlar = [i for i in ilanlar if kalsin(i)]

ILANLAR.parent.mkdir(exist_ok=True)
ILANLAR.write_text(json.dumps(ilanlar, ensure_ascii=False, indent=2), encoding="utf-8")
DURUM.write_text(json.dumps(sifirlar, ensure_ascii=False, indent=2), encoding="utf-8")


def gecer(kelime, metin):
    return re.search(r"\b" + re.escape(sade(kelime)), metin)


def degerlendir(ilan):
    """profil.yaml'a göre menü kategorisi ve puan ekler; elenen ilan için None döner."""
    metin = sade(f"{ilan['baslik']} {ilan['ozet'] or ''}")
    if any(gecer(k, metin) for k in profil["eleme_kelimeleri"]):
        return None
    if ilan["konum"] and not any(gecer(k, sade(ilan["konum"])) for k in profil["konumlar"]):
        return None
    kategori = next((kat for kat, kelimeler in profil["kategori_kelimeleri"].items()
                     if any(gecer(k, sade(ilan["baslik"])) for k in kelimeler)),
                    profil["kategoriler"].get(ilan["kategori"]))
    puan = sum(p for k, p in profil["anahtar_kelimeler"].items() if gecer(k, metin))
    if not kategori or (puan < profil["esik"] and kategori not in profil["esiksiz_kategoriler"]):
        return None
    return {**ilan, "kategori": kategori, "puan": puan}


def tarih(s, yil=True):
    d = date.fromisoformat(s)
    return f"{d.day} {AYLAR[d.month - 1]}" + (f" {d.year}" if yil else "")


env = Environment(loader=FileSystemLoader(KOK / "templates"), autoescape=True)
env.filters["tarih"] = tarih
env.filters["kalan"] = lambda s: (date.fromisoformat(s) - date.fromisoformat(bugun)).days

gecerli = [i for i in ilanlar if not i["son_tarih"] or i["son_tarih"] >= bugun]
uygun = [d for i in gecerli if (d := degerlendir(i))]
# Önce en acil, aynı günde en uygun; son tarihi olmayanlar en sonda.
sirali = sorted(uygun, key=lambda i: (i["son_tarih"] or "9999", -i["puan"]))
html = env.get_template("index.html").render(
    bugun=bugun,
    sayi=(date.fromisoformat(bugun) - ILK_SAYI).days // 3 + 1,
    saat=simdi.strftime("%H:%M"),
    yeni=sum(i["ilk_gorulme"] == bugun for i in sirali),
    ilanlar=sirali,
    yaklasan=[i for i in sirali if i["son_tarih"]][:5],
    # Başvurusu kapanmış olsa da sınav günü gelmemiş sınavlar takvimde kalır.
    sinavlar=sorted((i for i in ilanlar if (i.get("sinav_tarihi") or "") >= bugun),
                    key=lambda i: i["sinav_tarihi"]),
    kaynak_sayisi=len(kaynaklar),
    durumlar=durumlar,
    uyarilar={ad: n for ad, n in sifirlar.items() if n >= 2},
    taranan=len(gecerli),
    elenen=len(gecerli) - len(sirali),
)

(KOK / "site").mkdir(exist_ok=True)
(KOK / "site" / "index.html").write_text(html, encoding="utf-8")
shutil.copy(KOK / "templates" / "style.css", KOK / "site" / "style.css")
print("site/index.html yazildi")
