import xml.etree.ElementTree as ET

from istek import getir


def topla(kaynak):
    ilanlar = []
    for item in ET.fromstring(getir(kaynak["url"])).iter("item"):
        # Başlıklar "KURUM - İlan adı" biçiminde geliyor.
        kurum, _, baslik = item.findtext("title").partition(" - ")
        ilanlar.append({
            "baslik": baslik.strip(),
            "kurum": kurum.strip(),
            "kategori": item.findtext("category"),
            "ozet": None,
            "link": item.findtext("link"),
            "son_tarih": None,
            "konum": None,
        })
    return ilanlar
