import time
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser

import requests

USER_AGENT = "personal-brief/1.0 (+https://github.com/ysfylcnky/personal-brief)"
BEKLEME = 2  # saniye, siteleri yormamak için

_robots = {}


def getir(url):
    """Sayfayı robots.txt'e uyarak ve istekler arasında bekleyerek çeker."""
    kok = "{0.scheme}://{0.netloc}".format(urlsplit(url))
    if kok not in _robots:
        yanit = requests.get(kok + "/robots.txt", headers={"User-Agent": USER_AGENT}, timeout=30)
        _robots[kok] = RobotFileParser()
        _robots[kok].parse(yanit.text.splitlines() if yanit.ok else [])
    if not _robots[kok].can_fetch(USER_AGENT, url):
        raise PermissionError(f"robots.txt izin vermiyor: {url}")

    time.sleep(BEKLEME)
    yanit = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=30)
    yanit.raise_for_status()
    # Bayt döndürülür, karakter kodlamasını BeautifulSoup/json kendisi çözer.
    return yanit.content
