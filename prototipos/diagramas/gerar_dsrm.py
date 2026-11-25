"""Gera a faixa das seis etapas da DSRM para o slide 16.

Mostra onde o TCC I termina e o TCC II começa.
Saída: prototipos/diagramas/dsrm-tcc1-tcc2.png (fundo transparente)
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

ETAPAS = [
    ("Identificar", "o problema"),
    ("Definir os", "objetivos"),
    ("Projetar e", "desenvolver"),
    ("Demonstrar", "o artefato"),
    ("Avaliar", "o artefato"),
    ("Comunicar", "os resultados"),
]

# geometria
W = 1200
BW, BH = 178, 100
GAP = 20
X0 = (W - (6 * BW + 5 * GAP)) / 2
Y = 62
BAR_Y = 196
BAR_H = 38

caixas = ""
setas = ""
for i, (l1, l2) in enumerate(ETAPAS):
    x = X0 + i * (BW + GAP)
    cx = x + BW / 2
    caixas += f'''
  <g>
    <circle cx="{cx}" cy="34" r="16" fill="#17594a"/>
    <text x="{cx}" y="40" class="n" text-anchor="middle">{i + 1}</text>
    <rect x="{x}" y="{Y}" width="{BW}" height="{BH}" rx="12" fill="#ffffff"
          stroke="#17594a" stroke-width="2.2"/>
    <text x="{cx}" y="{Y + 44}" class="t" text-anchor="middle">{l1}</text>
    <text x="{cx}" y="{Y + 74}" class="t" text-anchor="middle">{l2}</text>
  </g>'''
    if i < 5:
        ax1 = x + BW + 3
        ax2 = x + BW + GAP - 3
        setas += f'<path d="M{ax1} {Y + BH / 2} H{ax2}" class="a"/>'


def barra(i_ini, i_fim, rotulo, cor):
    x1 = X0 + i_ini * (BW + GAP)
    x2 = X0 + i_fim * (BW + GAP) + BW
    meio = (x1 + x2) / 2
    return (
        f'<rect x="{x1}" y="{BAR_Y}" width="{x2 - x1}" height="{BAR_H}" rx="9" fill="{cor}"/>'
        f'<text x="{meio}" y="{BAR_Y + 26}" class="b" text-anchor="middle">{rotulo}</text>'
    )


barras = (
    barra(0, 1, "TCC I — esta entrega", "#17594a")
    + barra(2, 5, "TCC II", "#a7b1bb")
)

H = BAR_Y + BAR_H + 14

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:"Segoe UI",Arial,sans-serif;background:transparent}}
.w{{width:{W}px;height:{H}px;padding:6px}}
.n{{font-size:17px;font-weight:700;fill:#ffffff}}
.t{{font-size:23px;font-weight:600;fill:#17594a}}
.b{{font-size:19px;font-weight:700;fill:#ffffff}}
.a{{fill:none;stroke:#17594a;stroke-width:2.6;stroke-linecap:round;
    marker-end:url(#seta)}}
</style></head><body><div class="w">
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <marker id="seta" viewBox="0 0 10 10" refX="8" refY="5"
            markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" fill="#17594a"/>
    </marker>
  </defs>
  {setas}
  {caixas}
  {barras}
</svg>
</div></body></html>'''

aqui = Path(__file__).parent
(aqui / "dsrm-tcc1-tcc2.html").write_text(html, encoding="utf-8")
with sync_playwright() as p:
    nav = p.chromium.launch(channel="msedge")
    pg = nav.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
    pg.goto((aqui / "dsrm-tcc1-tcc2.html").as_uri())
    pg.locator(".w").screenshot(
        path=str(aqui / "dsrm-tcc1-tcc2.png"), omit_background=True
    )
    nav.close()
print("ok")
