from datetime import datetime
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from istek import getir


def topla(kaynak):
    ilanlar = {}
    # Her sayfada aynı 6 "öne çıkan" ilan da var; yeni link gelmeyince liste bitmiştir.
    for sayfa in range(1, 31):
        html = getir(f"{kaynak['url']}?page={sayfa}")
        yeni = 0
        for kart in BeautifulSoup(html, "html.parser").select("div.jobs"):
            link = urljoin(kaynak["url"], kart.a["href"])
            if link in ilanlar:
                continue
            ilanlar[link] = {
                "baslik": kart.h5.get_text(strip=True),
                "kurum": kart.select_one(".jobs-content-logo")["alt"].removesuffix(" logo"),
                "kategori": etiket(kart, "fa-briefcase"),
                "ozet": kart.select_one(".jobs-content-desc").get_text(strip=True),
                "link": link,
                "son_tarih": tarih(etiket(kart, "fa-clock")),
                "konum": etiket(kart, "fa-map-marker-alt"),
            }
            yeni += 1
        if not yeni:
            break
    return list(ilanlar.values())


def etiket(kart, ikon):
    """Kartın alt kısmında verilen ikonla başlayan etiketin metni."""
    i = kart.select_one(f".jobs-tag i.{ikon}")
    return " ".join(i.parent.get_text().split()) if i else None


def tarih(metin):
    try:
        return datetime.strptime(metin, "%d.%m.%Y").date().isoformat()
    except (TypeError, ValueError):
        return None
