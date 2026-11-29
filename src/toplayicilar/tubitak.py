from urllib.parse import urljoin

from bs4 import BeautifulSoup

from istek import getir


def topla(kaynak):
    ilanlar = []
    # Tüm TÜBİTAK duyuruları gelir; burslar profil.yaml'da başlıktaki "burs" ile ayrılır.
    # Sitenin "Burs" filtresi 2024'ten sonra kullanılmamış, o yüzden genel liste okunur.
    for sayfa in range(kaynak["sayfa"]):
        html = getir(f"{kaynak['url']}?page={sayfa}")
        for satir in BeautifulSoup(html, "html.parser").select(".view-duyurular .views-row"):
            a = satir.select_one(".views-field-title a")
            ilanlar.append({
                "baslik": a.get_text(strip=True),
                "kurum": "TÜBİTAK",
                "kategori": None,
                "ozet": satir.select_one(".views-field-field-ozet").get_text(strip=True),
                "link": urljoin(kaynak["url"], a["href"]),
                "son_tarih": None,
                "konum": None,
            })
    return ilanlar
