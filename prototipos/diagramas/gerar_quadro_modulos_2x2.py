"""Gera o quadro dos módulos em grade 2x2, compacto, para caber em meio slide.

Saída: prototipos/diagramas/quadro-modulos-2x2.png
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

ICON = {
    "regua": '<path d="M3 17l14-14 4 4L7 21zM7 13l2 2M10 10l2 2M13 7l2 2"/>',
    "moeda": '<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.5-1-1.6-1.5-3-1.5-1.7 0-3 .8-3 2s1.3 1.7 3 2 3 .8 3 2-1.3 2-3 2c-1.4 0-2.5-.5-3-1.5M12 6v2M12 16v2"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    "grafico": '<path d="M4 20V4M4 20h16M8 16l4-5 3 3 5-7"/>',
}


def ic(nome):
    return f'<svg class="ic" viewBox="0 0 24 24">{ICON[nome]}</svg>'


MODULOS = [
    ("regua", "Estrutura", "O que existe e quanto?", "120 m² de alvenaria no Térreo"),
    ("moeda", "Orçamento", "Quanto custa?", "120 m² × R$ 68,40 = R$ 8.208,00"),
    ("cal", "Cronograma", "Quando será feito?", "27/07 a 16/10"),
    ("grafico", "Indicadores", "Como está indo?", "86% executado, 15 dias de atraso"),
]

cards = "".join(
    f'''<div class="card"><div class="top"><span class="oi">{ic(i)}</span><b>{m}</b></div>
<div class="perg">{p}</div><div class="ex">{e}</div></div>'''
    for i, m, p, e in MODULOS)

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:"Segoe UI",Arial,sans-serif;color:#1d2733;background:#fff;width:660px}}
.grade{{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:6px}}
.card{{border:1px solid #d8dee5;border-radius:12px;padding:18px 18px 16px;background:#fff;
       border-top:4px solid #17594a;min-height:172px;display:flex;flex-direction:column;gap:6px}}
.top{{display:flex;align-items:center;gap:11px;margin-bottom:2px}}
.top b{{font-size:25px;color:#17594a;letter-spacing:-.01em}}
.ic{{width:25px;height:25px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}}
.oi{{width:44px;height:44px;border-radius:11px;background:#e3f3ea;color:#17594a;display:grid;place-items:center;flex:none}}
.perg{{font-size:21px;font-weight:600;line-height:1.25}}
.ex{{font-size:18px;color:#4f5b67;line-height:1.3;margin-top:auto}}
</style></head><body><div class="grade">{cards}</div></body></html>'''

aqui = Path(__file__).parent
(aqui / "quadro-modulos-2x2.html").write_text(html, encoding="utf-8")
with sync_playwright() as p:
    nav = p.chromium.launch(channel="msedge")
    pg = nav.new_page(viewport={"width": 660, "height": 430}, device_scale_factor=2)
    pg.goto((aqui / "quadro-modulos-2x2.html").as_uri())
    pg.locator(".grade").screenshot(path=str(aqui / "quadro-modulos-2x2.png"))
    nav.close()
print("ok")
