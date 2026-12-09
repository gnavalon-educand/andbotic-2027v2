"""Genera ../index.html (un sol fitxer, imatges incrustades) a partir de codi-font/index.html."""
import base64, os, re

here = os.path.dirname(os.path.abspath(__file__))
html = open(os.path.join(here, "index.html"), encoding="utf-8").read()

def inline(m):
    name = m.group(1)
    data = open(os.path.join(here, "assets", name), "rb").read()
    return "data:image/webp;base64," + base64.b64encode(data).decode()

out = re.sub(r"assets/([\w\-]+\.webp)", inline, html)
out = out.replace("../codi-etic-andbotic-challenge.pdf", "codi-etic-andbotic-challenge.pdf")
dest = os.path.join(os.path.dirname(here), "index.html")
open(dest, "w", encoding="utf-8").write(out)
print(f"{dest}: {len(out.encode('utf-8'))/1024:.0f} KB")
