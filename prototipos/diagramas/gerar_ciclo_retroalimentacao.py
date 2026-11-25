"""Gera o diagrama do ciclo de retroalimentação para o slide 13.

Quatro etapas ligadas em ciclo, com seta de retorno.
Saída: prototipos/diagramas/ciclo-retroalimentacao.png
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

ETAPAS = [
    ("Aponta", "o que foi executado"),
    ("Mede", "o avanço físico"),
    ("Compara", "com o previsto"),
    ("Decide", "mantém ou corrige"),
]

# geometria
W, H = 1180, 330
BW, BH = 236, 104          # caixa
GAP = 62                   # espaço entre caixas
X0 = (W - (4 * BW + 3 * GAP)) / 2
Y = 52
FIM_RET = 250              # y da seta de retorno

caixas = ""
setas = ""
for i, (titulo, desc) in enumerate(ETAPAS):
    x = X0 + i * (BW + GAP)
    cx = x + BW / 2
    caixas += f'''
  <g>
    <rect x="{x}" y="{Y}" width="{BW}" height="{BH}" rx="14" fill="#ffffff" stroke="#17594a" stroke-width="2.5"/>
    <rect x="{x}" y="{Y}" width="{BW}" height="7" rx="3.5" fill="#17594a"/>
    <text x="{cx}" y="{Y + 47}" class="t" text-anchor="middle">{titulo}</text>
    <text x="{cx}" y="{Y + 78}" class="d" text-anchor="middle">{desc}</text>
  </g>'''
    if i < 3:
        x1 = x + BW + 6
        x2 = x + BW + GAP - 6
        setas += f'<path d="M{x1} {Y + BH/2} H{x2}" class="a"/>'

# seta de retorno: desce da última caixa, volta e sobe na primeira
x_ini = X0 + 3 * (BW + GAP) + BW / 2
x_fim = X0 + BW / 2
setas += (
    f'<path d="M{x_ini} {Y + BH + 4} V{FIM_RET} H{x_fim} V{Y + BH + 10}" class="r"/>'
)

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:"Segoe UI",Arial,sans-serif;background:transparent}}
.w{{width:{W}px;height:{H}px;padding:6px}}
.t{{font-size:31px;font-weight:700;fill:#17594a}}
.d{{font-size:19px;fill:#4f5b67}}
.a{{fill:none;stroke:#17594a;stroke-width:3;stroke-linecap:round;
    marker-end:url(#seta)}}
.r{{fill:none;stroke:#8a95a1;stroke-width:2.5;stroke-dasharray:7 6;stroke-linecap:round;
    marker-end:url(#seta2)}}
.nota{{font-size:18px;fill:#8a95a1;font-style:italic}}
</style></head><body><div class="w">
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <marker id="seta" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 0 L10 5 L0 10 z" fill="#17594a"/>
    </marker>
    <marker id="seta2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 0 L10 5 L0 10 z" fill="#8a95a1"/>
    </marker>
  </defs>
  {setas}
  {caixas}
  <text x="{(x_ini + x_fim) / 2}" y="{FIM_RET - 12}" class="nota" text-anchor="middle">e o ciclo recomeça</text>
</svg>
</div></body></html>'''

aqui = Path(__file__).parent
(aqui / "ciclo-retroalimentacao.html").write_text(html, encoding="utf-8")
with sync_playwright() as p:
    nav = p.chromium.launch(channel="msedge")
    pg = nav.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
    pg.goto((aqui / "ciclo-retroalimentacao.html").as_uri())
    pg.locator(".w").screenshot(path=str(aqui / "ciclo-retroalimentacao.png"), omit_background=True)
    nav.close()
print("ok")
