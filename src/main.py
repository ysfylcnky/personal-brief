import hashlib
import importlib
import json
import logging
from datetime import date
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

KOK = Path(__file__).resolve().parent.parent
ILANLAR = KOK / "data" / "ilanlar.json"

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

kaynaklar = yaml.safe_load((KOK / "kaynaklar.yaml").read_text(encoding="utf-8"))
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
            "ilk_gorulme": date.today().isoformat(),
        })
        gorulen.add(ilan["link"])
        yeni += 1
    logging.info("%s: %d ilan geldi, %d yeni", kaynak["ad"], len(gelenler), yeni)

ILANLAR.parent.mkdir(exist_ok=True)
ILANLAR.write_text(json.dumps(ilanlar, ensure_ascii=False, indent=2), encoding="utf-8")

env = Environment(loader=FileSystemLoader(KOK / "templates"), autoescape=True)
html = env.get_template("index.html").render(
    baslik="Personal Brief",
    ilanlar=sorted(ilanlar, key=lambda i: i["son_tarih"] or "9999"),
)

(KOK / "site").mkdir(exist_ok=True)
(KOK / "site" / "index.html").write_text(html, encoding="utf-8")
print("site/index.html yazildi")
