"""Exporta os protótipos HTML das telas para PNG (escala 2x) e copia para o Overleaf.

Uso: python prototipos/renderizar.py apontamento indicadores
"""
import shutil
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

AQUI = Path(__file__).parent
TELAS = AQUI / "telas"
OVERLEAF = AQUI.parent / "overleaf" / "figuras" / "prototipos"

# nome do HTML -> (seletor recortado, largura da janela)
ALVOS = {
    "apontamento": (".palco", 1280),
    "indicadores": ("body", 1326),
    "orcamento": ("body", 1120),
    "portal": (".palco", 1280),
    "estrutura": ("body", 1120),
}
# protótipos que não entram na monografia (não são copiados para o Overleaf)
SO_LOCAL = {"estrutura"}

nomes = sys.argv[1:] or list(ALVOS)
with sync_playwright() as p:
    nav = p.chromium.launch(channel="msedge")
    for nome in nomes:
        seletor, largura = ALVOS[nome]
        pg = nav.new_page(viewport={"width": largura, "height": 900}, device_scale_factor=2)
        uri = (TELAS / f"{nome}.html").as_uri()
        if nome in ("apontamento", "portal"):
            uri += "?export=1"
        pg.goto(uri)
        pg.add_style_tag(content=".palco{width:max-content;margin:0 auto}")
        png = TELAS / f"{nome}.png"
        pg.locator(seletor).screenshot(path=str(png))
        if nome not in SO_LOCAL:
            shutil.copyfile(png, OVERLEAF / f"prot-{nome}.png")
        print(nome, "->", png)
        pg.close()
    nav.close()
