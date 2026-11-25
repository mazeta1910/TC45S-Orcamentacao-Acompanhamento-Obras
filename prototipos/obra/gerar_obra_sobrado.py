"""Monta a figura do sobrado do estudo de caso para o slide 17.

Recorta as margens brancas das pranchas e põe térreo e pavimento superior
lado a lado, com rótulo discreto em cada um.
Saída: prototipos/obra/obra-sobrado.png (fundo transparente)
"""
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

aqui = Path(__file__).parent

PLANTAS = [
    ("obra-planta-terreo.png", "Térreo"),
    ("obra-planta-superior.png", "Pavimento superior"),
]

ALTURA = 760   # altura de cada planta na figura final


def recortar(caminho: Path, margem: int = 12) -> Image.Image:
    im = Image.open(caminho).convert("L")
    # caixa do conteúdo: pixels mais escuros que 250
    mascara = im.point(lambda p: 255 if p < 250 else 0)
    caixa = mascara.getbbox()
    im = Image.open(caminho).convert("RGB").crop(
        (
            max(caixa[0] - margem, 0),
            max(caixa[1] - margem, 0),
            min(caixa[2] + margem, im.width),
            min(caixa[3] + margem, im.height),
        )
    )
    largura = round(im.width * ALTURA / im.height)
    return im.resize((largura, ALTURA), Image.LANCZOS)


recortadas = []
for nome, rotulo in PLANTAS:
    im = recortar(aqui / nome)
    destino = aqui / f"_tmp_{nome}"
    im.save(destino)
    recortadas.append((destino.name, rotulo, im.width))

GAP = 48
W = sum(l for _, _, l in recortadas) + GAP + 40
H = ALTURA + 74

figuras = ""
x = 20
for nome, rotulo, largura in recortadas:
    figuras += f'''
  <figure style="left:{x}px">
    <img src="{nome}" width="{largura}" height="{ALTURA}">
    <figcaption>{rotulo}</figcaption>
  </figure>'''
    x += largura + GAP

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:transparent;font-family:"Segoe UI",Arial,sans-serif}}
.w{{position:relative;width:{W}px;height:{H}px;padding:8px}}
figure{{position:absolute;top:8px;text-align:center}}
figure img{{display:block;background:#fff;border:1px solid #c9d2d9;border-radius:6px}}
figcaption{{margin-top:10px;font-size:19px;font-weight:600;color:#17594a;
            letter-spacing:.2px}}
</style></head><body><div class="w">{figuras}</div></body></html>'''

(aqui / "obra-sobrado.html").write_text(html, encoding="utf-8")
with sync_playwright() as p:
    nav = p.chromium.launch(channel="msedge")
    pg = nav.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
    pg.goto((aqui / "obra-sobrado.html").as_uri())
    pg.locator(".w").screenshot(path=str(aqui / "obra-sobrado.png"), omit_background=True)
    nav.close()

for nome, _, _ in recortadas:
    (aqui / nome).unlink(missing_ok=True)
print("ok", W, H)
