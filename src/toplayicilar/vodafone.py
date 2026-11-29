import json
from urllib.parse import urljoin

from istek import getir


def topla(kaynak):
    # jobs.vodafone.com sayfası JS ile çalışıyor; aynı veriyi veren JSON uç noktası
    # (robots.txt'te izinli) sayfa sayfa (10'ar ilan) okunur.
    ilanlar = []
    for _ in range(30):
        veri = json.loads(getir(f"{kaynak['url']}&start={len(ilanlar)}"))["data"]
        for p in veri["positions"]:
            ilanlar.append({
                "baslik": p["name"],
                "kurum": "Vodafone",
                "kategori": "Tam Zamanlı",
                "ozet": p["department"],
                "link": urljoin(kaynak["url"], p["positionUrl"]),
                "son_tarih": None,
                "konum": p["location"],
            })
        if not veri["positions"] or len(ilanlar) >= veri["count"]:
            break
    return ilanlar
