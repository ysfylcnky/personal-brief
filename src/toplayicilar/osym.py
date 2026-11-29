import re
from datetime import datetime
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from istek import getir


def topla(kaynak):
    ilanlar = []
    for satir in BeautifulSoup(getir(kaynak["url"]), "html.parser").select("#stTakvimListTable tr"):
        hucre = {td.get("data-label"): td for td in satir.find_all("td")}
        if not hucre or hucre["Sınav Adı"].a.get_text(strip=True) not in kaynak["sinavlar"]:
            continue
        basvuru = tarihler(hucre["Başvuru Tarihi"])
        ad = hucre["Sınav Adı"].select_one(".st-takvim-list-sinav-adi").get_text(strip=True)
        ilanlar.append({
            "baslik": ad,
            "kurum": "ÖSYM",
            "kategori": "Sınav",
            "ozet": hucre["Sınav Adı"].select_one(".st-takvim-list-uzun").get_text(strip=True),
            # Sınav grubu sayfası her dönemde aynı; dönemleri ayırmak için adı eklenir.
            "link": urljoin(kaynak["url"], hucre["Sınav Adı"].a["href"]) + "#" + ad,
            "son_tarih": basvuru[-1] if basvuru else None,
            "konum": None,
            "basvuru_baslangic": basvuru[0] if basvuru else None,
            "sinav_tarihi": next(iter(tarihler(hucre["Sınav Tarihi"])), None),
        })
    return ilanlar


def tarihler(td):
    return [datetime.strptime(t, "%d.%m.%Y").date().isoformat()
            for t in re.findall(r"\d\d\.\d\d\.\d{4}", td.get_text())]
