from pathlib import Path

from jinja2 import Environment, FileSystemLoader

KOK = Path(__file__).resolve().parent.parent

env = Environment(loader=FileSystemLoader(KOK / "templates"))
html = env.get_template("index.html").render(baslik="Personal Brief")

(KOK / "site").mkdir(exist_ok=True)
(KOK / "site" / "index.html").write_text(html, encoding="utf-8")
print("site/index.html yazildi")
