"""Renderiza o modelo 3D do sobrado em PNG (fundo transparente).

Saída: prototipos/obra/sobrado-3d.png
       prototipos/obra/sobrado-3d-diagonal.png (outro ângulo)
"""
from pathlib import Path
from urllib.parse import quote

from playwright.sync_api import sync_playwright

aqui = Path(__file__).parent
pagina = aqui / "sobrado3d.html"

VISTAS = [
    ("sobrado-3d.png", "az=38&el=18&d=42"),
    ("sobrado-3d-diagonal.png", "az=66&el=24&d=40"),
    ("sobrado-3d-frente.png", "az=8&el=12&d=40"),
]

with sync_playwright() as p:
    nav = p.chromium.launch(channel="msedge", args=["--use-gl=angle", "--enable-unsafe-swiftshader"])
    pg = nav.new_page(viewport={"width": 1200, "height": 760}, device_scale_factor=2)
    for saida, qs in VISTAS:
        pg.goto(f"{pagina.as_uri()}?{qs}")
        pg.wait_for_timeout(2500)
        pg.screenshot(path=str(aqui / saida), omit_background=True)
        print("ok", saida)
    nav.close()
