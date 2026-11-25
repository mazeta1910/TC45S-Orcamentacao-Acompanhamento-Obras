"""Gera a imagem do quadro dos módulos do engenheiro para a apresentação (não entra na monografia)."""
from pathlib import Path

from playwright.sync_api import sync_playwright

ICON = {
    "regua": '<path d="M3 17l14-14 4 4L7 21zM7 13l2 2M10 10l2 2M13 7l2 2"/>',
    "moeda": '<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.5-1-1.6-1.5-3-1.5-1.7 0-3 .8-3 2s1.3 1.7 3 2 3 .8 3 2-1.3 2-3 2c-1.4 0-2.5-.5-3-1.5M12 6v2M12 16v2"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    "grafico": '<path d="M4 20V4M4 20h16M8 16l4-5 3 3 5-7"/>',
    "dir": '<path d="M10 7l5 5-5 5"/>',
}


def ic(nome):
    return f'<svg class="ic" viewBox="0 0 24 24">{ICON[nome]}</svg>'


MODULOS = [
    ("regua", "Estrutura", "O que existe no projeto e quanto?", "120 m² de alvenaria no Térreo"),
    ("moeda", "Orçamento", "Quanto custa?", "120 m² × R$ 68,40 = R$ 8.208,00"),
    ("cal", "Cronograma", "Quando será feito?", "Alvenaria do Térreo de 27/07 a 16/10"),
    ("grafico", "Indicadores", "Como está indo?", "86% executado, 15 dias de atraso"),
]
linhas = "".join(
    f'<tr><td><span class="mod"><span class="oi">{ic(i)}</span>{m}</span></td><td class="perg">{p}</td><td class="ex">{e}</td></tr>'
    for i, m, p, e in MODULOS)

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:"Segoe UI",Arial,sans-serif;color:#1d2733;background:#fff;width:1100px}}
.q{{padding:8px}}
table{{width:100%;border-collapse:separate;border-spacing:0;border:1px solid #d8dee5;border-radius:12px;overflow:hidden;font-size:22px}}
th{{background:#17594a;color:#fff;text-align:left;font-size:17px;text-transform:uppercase;letter-spacing:.05em;padding:14px 20px;font-weight:600}}
td{{padding:18px 20px;border-top:1px solid #e1e6eb;vertical-align:middle}}
tr:nth-child(odd) td{{background:#f6f9f8}}
.ic{{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}}
.mod{{display:flex;align-items:center;gap:12px;font-weight:700;color:#17594a}}
.oi{{width:42px;height:42px;border-radius:10px;background:#e3f3ea;display:grid;place-items:center;flex:none}}
.perg{{font-weight:600}} .ex{{color:#4f5b67}}
</style></head><body><div class="q">
<table><tr><th style="width:24%">Menu</th><th style="width:36%">Pergunta que responde</th><th>Exemplo</th></tr>{linhas}</table>
</div></body></html>'''

aqui = Path(__file__).parent
(aqui / "quadro-modulos.html").write_text(html, encoding="utf-8")
with sync_playwright() as p:
    nav = p.chromium.launch(channel="msedge")
    pg = nav.new_page(viewport={"width": 1100, "height": 600}, device_scale_factor=2)
    pg.goto((aqui / "quadro-modulos.html").as_uri())
    pg.locator(".q").screenshot(path=str(aqui / "quadro-modulos.png"))
    nav.close()
print("ok")
