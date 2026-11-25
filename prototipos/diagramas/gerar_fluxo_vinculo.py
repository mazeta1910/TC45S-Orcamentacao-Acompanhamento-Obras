"""Gera o diagrama do fluxo do quantitativo para o slide 22.

Três origens convergem para validação, alocação e item; daí o vínculo leva à
linha de orçamento, e o preço se forma no sentido inverso até o preço final.
Saída: prototipos/diagramas/fluxo-vinculo.png (fundo transparente)
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

W, H = 890, 380

VERDE = "#17594a"
CINZA = "#4f5b67"
TRACO = "#97a4ad"

svg = []


def box(x, y, w, h, titulo, desc="", *, destaque=False, tracejado=False, escuro=False):
    estilo = f'stroke-dasharray="6 5" stroke="{TRACO}"' if tracejado else ""
    fundo = "#17594a" if escuro else ("#eef4f1" if destaque else "#ffffff")
    borda = "#17594a" if escuro else ("#17594a" if not tracejado else TRACO)
    svg.append(
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" '
        f'fill="{fundo}" stroke="{borda}" stroke-width="2.3" {estilo}/>'
    )
    cor_t = "#ffffff" if escuro else (CINZA if tracejado else VERDE)
    cor_d = "#cfe0da" if escuro else "#5b6870"
    cx = x + w / 2
    if desc:
        # quebra a descrição em linhas curtas, para caber com folga
        palavras = desc.split()
        linhas, atual = [], ""
        for p in palavras:
            teste = f"{atual} {p}".strip()
            if len(teste) <= 19:
                atual = teste
            else:
                linhas.append(atual)
                atual = p
        if atual:
            linhas.append(atual)
        bloco = 16 + 13 * len(linhas)
        y_t = y + (h - bloco) / 2 + 12
        svg.append(f'<text x="{cx}" y="{y_t}" class="t" fill="{cor_t}" text-anchor="middle">{titulo}</text>')
        for i, ln in enumerate(linhas):
            svg.append(f'<text x="{cx}" y="{y_t + 16 + i * 13}" class="d" fill="{cor_d}" text-anchor="middle">{ln}</text>')
    else:
        svg.append(f'<text x="{cx}" y="{y + h / 2 + 6}" class="t" fill="{cor_t}" text-anchor="middle">{titulo}</text>')


def seta(x1, y1, x2, y2):
    svg.append(f'<path d="M{x1} {y1} L{x2} {y2}" class="a"/>')


def linha(x1, y1, x2, y2):
    svg.append(f'<path d="M{x1} {y1} L{x2} {y2}" class="l"/>')


# ---------------------------------------------------------------- origens
svg.append(f'<rect x="6" y="30" width="152" height="200" rx="11" fill="none" '
           f'stroke="{TRACO}" stroke-width="1.6" stroke-dasharray="6 5"/>')
svg.append('<rect x="18" y="22" width="80" height="18" fill="#ffffff"/>')
svg.append(f'<text x="24" y="36" class="cap" fill="{TRACO}">ORIGENS</text>')

ORIGENS = [
    ("Planilha", "arquitetônica"),
    ("Extração", "estrutural"),
    ("Extração de", "instalações"),
]
for i, (l1, l2) in enumerate(ORIGENS):
    y = 46 + i * 62
    box(16, y, 132, 52, l1, l2, tracejado=True)

# convergência
for i in range(3):
    yc = 46 + i * 62 + 26
    linha(148, yc, 162, yc)
linha(162, 72, 162, 196)
seta(162, 134, 214, 134)

# ------------------------------------------------------- caminho principal
box(216, 96, 140, 76, "Validação", "tipo, unidade e quantidade", destaque=True)
seta(356, 134, 374, 134)
box(376, 96, 140, 76, "Alocação", "pavimento ou obra geral")
seta(516, 134, 530, 134)
box(532, 96, 96, 76, "Item", "quantitativo", destaque=True)

# trecho do vínculo, com folga e o rótulo acima da seta
linha(628, 134, 684, 134)
svg.append(f'<text x="656" y="124" class="rot" fill="{CINZA}" text-anchor="middle">vínculo</text>')

# decisão
svg.append(f'<polygon points="760,80 836,134 760,188 684,134" fill="#ffffff" '
           f'stroke="{VERDE}" stroke-width="2.4"/>')
svg.append(f'<text x="760" y="130" class="t2" fill="{VERDE}" text-anchor="middle">Unidade</text>')
svg.append(f'<text x="760" y="150" class="t2" fill="{VERDE}" text-anchor="middle">compatível?</text>')

seta(760, 188, 760, 264)
svg.append(f'<text x="772" y="232" class="rot" fill="{CINZA}">sim</text>')

# ------------------------------------------------------ formação do preço
box(660, 268, 200, 72, "Linha de orçamento", "composição ou cotação")
seta(660, 304, 646, 304)
box(498, 272, 148, 64, "Custo direto")
seta(498, 304, 466, 304)
box(386, 278, 80, 52, "BDI")
seta(386, 304, 354, 304)
box(124, 268, 230, 72, "Preço final", escuro=True)

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:transparent;font-family:"Segoe UI",Arial,sans-serif}}
.w{{width:{W}px;height:{H}px}}
.t{{font-size:18px;font-weight:700}}
.t2{{font-size:15px;font-weight:700}}
.d{{font-size:13px}}
.a{{fill:none;stroke:{VERDE};stroke-width:2.4;stroke-linecap:round;
    marker-end:url(#seta)}}
.l{{fill:none;stroke:{VERDE};stroke-width:2.2}}
.cap{{font-size:12px;font-weight:700;letter-spacing:1px}}
.rot{{font-size:13px;font-style:italic}}
</style></head><body><div class="w">
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <marker id="seta" viewBox="0 0 10 10" refX="8" refY="5"
            markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" fill="{VERDE}"/>
    </marker>
  </defs>
  {''.join(svg)}
</svg>
</div></body></html>'''

aqui = Path(__file__).parent
(aqui / "fluxo-vinculo.html").write_text(html, encoding="utf-8")

with sync_playwright() as p:
    nav = p.chromium.launch(channel="msedge")
    pg = nav.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
    pg.goto((aqui / "fluxo-vinculo.html").as_uri())
    pg.locator(".w").screenshot(path=str(aqui / "fluxo-vinculo.png"), omit_background=True)
    nav.close()
print("ok")
