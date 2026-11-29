import hashlib
import importlib
import json
import logging
import shutil
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

KOK = Path(__file__).resolve().parent.parent
ILANLAR = KOK / "data" / "ilanlar.json"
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
gorulen = {i["link"] for i in ilanlar}

for kaynak in kaynaklar:
    try:
        gelenler = importlib.import_module(f"toplayicilar.{kaynak['toplayici']}").topla(kaynak)
    except Exception:
        logging.exception("%s hata verdi, atlaniyor", kaynak["ad"])
        continue

    yeni = 0
    for ilan in gelenler:
        if not ilan.get("link") or ilan["link"] in gorulen:
            continue
        ilanlar.append({
            "id": hashlib.sha1(ilan["link"].encode()).hexdigest()[:12],
            **ilan,
            "kaynak": kaynak["ad"],
            "ilk_gorulme": bugun,
        })
        gorulen.add(ilan["link"])
        yeni += 1
    logging.info("%s: %d ilan geldi, %d yeni", kaynak["ad"], len(gelenler), yeni)

ILANLAR.parent.mkdir(exist_ok=True)
ILANLAR.write_text(json.dumps(ilanlar, ensure_ascii=False, indent=2), encoding="utf-8")


def tarih(s, yil=True):
    d = date.fromisoformat(s)
    return f"{d.day} {AYLAR[d.month - 1]}" + (f" {d.year}" if yil else "")


env = Environment(loader=FileSystemLoader(KOK / "templates"), autoescape=True)
env.filters["tarih"] = tarih
env.filters["kalan"] = lambda s: (date.fromisoformat(s) - date.fromisoformat(bugun)).days

# Süresi geçenler sona, kalanlar son tarihe göre; son tarihi olmayanlar onlardan önce en sonda.
sirali = sorted(ilanlar, key=lambda i: ((i["son_tarih"] or "9999") < bugun, i["son_tarih"] or "9999"))
html = env.get_template("index.html").render(
    bugun=bugun,
    sayi=(date.fromisoformat(bugun) - ILK_SAYI).days // 3 + 1,
    saat=simdi.strftime("%H:%M"),
    yeni=sum(i["ilk_gorulme"] == bugun for i in ilanlar),
    ilanlar=sirali,
    yaklasan=[i for i in sirali if i["son_tarih"] and i["son_tarih"] >= bugun][:5],
    kategoriler=profil["kategoriler"],
    kaynak_sayisi=len(kaynaklar),
    elenen=0,
)

(KOK / "site").mkdir(exist_ok=True)
(KOK / "site" / "index.html").write_text(html, encoding="utf-8")
shutil.copy(KOK / "templates" / "style.css", KOK / "site" / "style.css")
print("site/index.html yazildi")
