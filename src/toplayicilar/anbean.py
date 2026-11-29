from datetime import date
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from istek import getir

AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran",
         "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]


def topla(kaynak):
    ilanlar = []
    bugun = date.today()
    yil = onceki_ay = None
    # Liste son başvuru tarihine göre yeniden eskiye sıralı; süresi geçenler de listede.
    for sayfa in range(1, 6):
        kartlar = BeautifulSoup(getir(f"{kaynak['url']}?page={sayfa}"), "html.parser").select(
            "div.joblistings-jobItem")
        for kart in kartlar:
            bilgi = {s[0].get_text(strip=True): s[1].get_text(strip=True)
                     for s in (d.find_all("span") for d in kart.select(".mini-eventCard-dateItem"))}
            gun, ay = bilgi["Son Başvuru"].split()
            ay = AYLAR.index(ay) + 1
            # Kartta yıl yazmıyor. En geç tarih geçen aydan da eskiyse gelecek yıldır;
            # sonra sıra boyunca ay büyüdüğünde bir önceki yıla geçilmiştir.
            if yil is None:
                yil = bugun.year + (ay < bugun.month - 1)
            elif ay > onceki_ay:
                yil -= 1
            onceki_ay = ay
            ilanlar.append({
                "baslik": kart.h6.get_text(strip=True),
                "kurum": kart.select_one('img[alt$=" logo"]')["alt"].removesuffix(" logo"),
                "kategori": bilgi["Tür"],
                "ozet": kart.p.get_text(strip=True),
                "link": urljoin(kaynak["url"], kart.a["href"]),
                "son_tarih": date(yil, ay, int(gun)).isoformat(),
                "konum": None,
            })
        if not kartlar or ilanlar[-1]["son_tarih"] < bugun.isoformat():
            break
    return ilanlar
