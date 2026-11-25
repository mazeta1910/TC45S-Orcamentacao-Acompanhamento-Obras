"""Gera o diagrama da propagação de uma correção para o slide 23.

A correção do quantitativo dispara uma transação de quatro passos; ao fim,
ou tudo se confirma, ou tudo se desfaz (RNF04).
Saída: prototipos/diagramas/fluxo-propagacao.png (fundo transparente)
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

W, H = 935, 330

VERDE = "#17594a"
CINZA = "#4f5b67"
TRACO = "#97a4ad"

svg = []


def box(x, y, w, h, titulo, desc="", *, destaque=False, tracejado=False, escuro=False, quebra=19):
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
        palavras = desc.split()
        linhas, atual = [], ""
        for p in palavras:
            teste = f"{atual} {p}".strip()
            if len(teste) <= quebra:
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


# ----------------------------------------------------------------- gatilho
box(6, 60, 134, 84, "Correção", "do quantitativo", destaque=True)
seta(140, 102, 168, 102)

# --------------------------------------------------------------- transação
svg.append(f'<rect x="154" y="30" width="654" height="146" rx="11" fill="none" '
           f'stroke="{TRACO}" stroke-width="1.6" stroke-dasharray="6 5"/>')
svg.append('<rect x="166" y="22" width="196" height="18" fill="#ffffff"/>')
svg.append(f'<text x="172" y="36" class="cap" fill="{TRACO}">TRANSAÇÃO TUDO OU NADA</text>')

PASSOS = [
    ("Atualiza", "o item", 19),
    ("Recalcula", "as linhas vinculadas", 19),
    ("Recalcula", "custo direto, BDI e preço final", 19),
    ("Recalcula", "indicadores e curva", 12),
]
for i, (titulo, desc, quebra) in enumerate(PASSOS):
    x = 170 + i * 160
    box(x, 60, 144, 84, titulo, desc, quebra=quebra)
    if i < len(PASSOS) - 1:
        seta(x + 144, 102, x + 158, 102)

# ------------------------------------------------------------------ desfecho
seta(722, 144, 722, 204)
svg.append(f'<polygon points="722,206 798,260 722,314 646,260" fill="#ffffff" '
           f'stroke="{VERDE}" stroke-width="2.4"/>')
svg.append(f'<text x="722" y="256" class="t2" fill="{VERDE}" text-anchor="middle">Concluída</text>')
svg.append(f'<text x="722" y="276" class="t2" fill="{VERDE}" text-anchor="middle">sem erros?</text>')

seta(646, 260, 597, 260)
svg.append(f'<text x="621" y="250" class="rot" fill="{CINZA}" text-anchor="middle">sim</text>')
box(375, 218, 220, 84, "Confirma", "visões do engenheiro e do cliente atualizadas", escuro=True, quebra=26)

seta(798, 260, 833, 260)
svg.append(f'<text x="815" y="250" class="rot" fill="{CINZA}" text-anchor="middle">não</text>')
box(835, 226, 94, 68, "Desfaz", "sem efeito", tracejado=True)

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:transparent;font-family:"Segoe UI",Arial,sans-serif}}
.w{{width:{W}px;height:{H}px}}
.t{{font-size:18px;font-weight:700}}
.t2{{font-size:15px;font-weight:700}}
.d{{font-size:13px}}
.a{{fill:none;stroke:{VERDE};stroke-width:2.4;stroke-linecap:round;
    marker-end:url(#seta)}}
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
(aqui / "fluxo-propagacao.html").write_text(html, encoding="utf-8")

with sync_playwright() as p:
    nav = p.chromium.launch(channel="msedge")
    pg = nav.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
    pg.goto((aqui / "fluxo-propagacao.html").as_uri())
    pg.locator(".w").screenshot(path=str(aqui / "fluxo-propagacao.png"), omit_background=True)
    nav.close()
print("ok")
