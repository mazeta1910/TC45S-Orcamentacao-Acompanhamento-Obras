"""Gera o HTML do protótipo do módulo Estrutura (visão do engenheiro).

Reaproveita o cabeçalho, o estilo e o menu lateral de orcamento.html, que deve ser gerado antes.
"""
import re
from pathlib import Path


def br(v, casas=2):
    return f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


ICON = {
    "subir": '<path d="M12 20V9M7 14l5-5 5 5M5 4h14"/>',
    "mais": '<path d="M12 5v14M5 12h14"/>',
    "elo": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "semelo": '<path d="M10 14a4 4 0 0 0 5.7 0l1-1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7M4 4l16 16"/>',
    "pontos": '<circle cx="12" cy="5" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="12" cy="19" r="1"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    "alerta": '<path d="M12 3l10 18H2zM12 10v5M12 18h.01"/>',
    "dir": '<path d="M10 7l5 5-5 5"/>',
    "arq": '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9zM14 3v6h6M8 13h8M8 17h5"/>',
    "girar": '<path d="M20 11a8 8 0 1 0-2.3 5.7M20 4v7h-7"/>',
    "regua": '<path d="M3 17l14-14 4 4L7 21zM7 13l2 2M10 10l2 2M13 7l2 2"/>',
    "viga": '<path d="M4 6h16M4 18h16M8 6v12M16 6v12"/>',
    "gota": '<path d="M12 3c4 5 6 8 6 11a6 6 0 0 1-12 0c0-3 2-6 6-11z"/>',
    "busca": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
}


def ic(nome, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24">{ICON[nome]}</svg>'


orc = Path(__file__).with_name("orcamento.html").read_text(encoding="utf-8")
estilo = re.search(r"<style>.*?</style>", orc, re.S).group(0)
header = re.search(r"<header>.*?</header>", orc, re.S).group(0)
header = header.replace('<a>Estrutura</a><a class="at">Orçamento</a>', '<a class="at">Estrutura</a><a>Orçamento</a>')
aside = re.search(r"<aside>.*?</aside>", orc, re.S).group(0)
aside = aside.replace("no et sel", "no et").replace(
    '<div class="no et">Instalações hidrossanitárias', '<div class="no et sel">Instalações hidrossanitárias')

# Arquivos de origem dos quantitativos (disciplina, ferramenta, arquivo, data, itens, ícone)
ORIGENS = [
    ("Arquitetônico", "Planilha padronizada", "quantitativos-arq-v3.xlsx", "14/10/2026", 28, "regua"),
    ("Estrutural", "AltoQi Eberick", "sobrado-estrutural.xlsx", "02/09/2026", 19, "viga"),
    ("Instalações", "AltoQi Builder", "sobrado-hidro-eletrico.xlsx", "01/09/2026", 16, "gota"),
]
cards = ""
for disc, ferr, arq, data, n, icone in ORIGENS:
    cards += f'''<div class="orig-card"><span class="oi">{ic(icone)}</span>
<div><b>{disc}</b><small>{ferr} · {n} itens</small><small class="arq">{ic("arq","ic mi")}{arq} · {data}</small></div>
<span class="bt" title="Reimportar">{ic("girar")}</span></div>'''

# Itens da etapa selecionada (descrição, un., quantidade, nova quantidade | None, linhas no orçamento)
ITENS = [
    ("Tubulação de água fria PVC soldável 25 mm", "m", 86.40, 92.10, 2),
    ("Tubulação de água quente PPR 25 mm", "m", 32.10, None, 2),
    ("Tubulação de esgoto PVC 100 mm", "m", 41.20, None, 2),
    ("Tubulação de esgoto PVC 40 mm", "m", 28.60, 31.40, 2),
    ("Registro de gaveta 3/4\"", "un", 12, None, 1),
    ("Caixa sifonada 150×150×50 mm", "un", 6, None, 1),
    ("Reservatório de polietileno 1.000 L", "un", 2, None, 0),
]
linhas = ""
for desc, un, q, novo, nl in ITENS:
    casas = 0 if un == "un" else 2
    if novo is not None:
        quant = f'<span class="velho">{br(q, casas)}</span><b class="novo">{br(novo, casas)}</b>'
        cls = ' class="alt"'
    else:
        quant = br(q, casas)
        cls = ""
    if nl:
        vin = f'<span class="vin">{ic("elo","ic elo")}{nl} {"linha" if nl == 1 else "linhas"}</span>'
    else:
        vin = f'<span class="vin sem">{ic("semelo","ic elo")}não orçado</span>'
    linhas += f'''<tr{cls}><td class="b">{desc}</td>
<td><span class="tag ins">Instalações</span><small class="m">Builder · 01/09/2026</small></td>
<td class="c">{un}</td><td class="n">{quant}</td><td>{vin}</td><td class="c"><span class="kb">{ic("pontos")}</span></td></tr>'''

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">{estilo}<style>
.origens{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:12px}}
.orig-card{{display:flex;align-items:flex-start;gap:9px;background:#fff;border:1px solid #d8dee5;border-radius:8px;padding:9px 10px}}
.orig-card b{{font-size:13.5px}} .orig-card small{{display:block;font-size:12px;color:#66727f}}
.orig-card .arq{{display:flex;align-items:center;gap:4px;color:#8a95a1;font-size:11.5px;margin-top:1px}}
.orig-card .mi{{width:12px;height:12px}}
.orig-card .bt{{margin-left:auto;width:26px;height:26px}} .orig-card .bt .ic{{width:14px;height:14px}}
.oi{{width:30px;height:30px;border-radius:7px;background:#e3f3ea;color:#17594a;display:grid;place-items:center;flex:none}}
.oi .ic{{width:17px;height:17px}}
.aviso{{display:flex;align-items:center;gap:8px;background:#fdf5e6;border:1px solid #efd4a2;color:#7a4b00;border-radius:8px;padding:8px 12px;font-size:13px;margin-bottom:10px}}
.aviso .ic{{width:16px;height:16px}} .aviso a{{margin-left:auto;font-weight:600;display:flex;align-items:center;gap:3px}}
.cab{{display:flex;align-items:center;gap:8px;padding:9px 10px;border-bottom:1px solid #d8dee5}}
.cab .m{{font-size:13px}} .cab h2{{font-size:15px}}
.tag.ins{{background:#e3ecf7;color:#2b5797}}
tr.alt td{{background:#fdf8ee}} tr.alt td:first-child{{box-shadow:inset 3px 0 0 #c9861a}}
.velho{{color:#8a95a1;text-decoration:line-through;margin-right:6px}} .novo{{color:#9a5b00}}
.vin{{display:inline-flex;align-items:center;gap:5px;font-size:12.5px;color:#17594a;font-weight:600}}
.vin .elo{{width:14px;height:14px}} .vin.sem{{color:#a0522d}}
.res{{display:flex;gap:18px;padding:8px 10px;font-size:12.5px;color:#4f5b67;background:#f8fafb;border-top:1px solid #d8dee5}}
.res b{{color:#1d2733}}
</style></head><body>
{header}
<div class="corpo">
{aside}
<main>
  <div class="tit"><h1>Estrutura da obra</h1><span class="chip">4 pavimentos · 14 etapas · 63 itens</span>
    <div class="dir"><div class="busca">{ic("busca")}Buscar item</div>
      <div class="bt" title="Importar extração de projeto">{ic("subir")}</div>
      <div class="bt pri" title="Novo item">{ic("mais")}</div></div></div>
  <div class="origens">{cards}</div>
  <div class="aviso">{ic("alerta")}<span><b>Reimportação de sobrado-hidro-eletrico-rev2.xlsx</b> · 2 itens com quantidade alterada aguardam confirmação; as linhas vinculadas serão recalculadas</span><a>Revisar{ic("dir")}</a></div>
  <div class="painel">
    <div class="cab"><span class="m">Obra geral ›</span><h2>Instalações hidrossanitárias</h2><span class="chip">7 itens</span></div>
    <table><tr><th>Item quantitativo</th><th>Disciplina de origem</th><th class="c">Un.</th><th class="n">Quantidade</th><th>No orçamento</th><th></th></tr>
    {linhas}</table>
    <div class="res"><span><b>6</b> itens vinculados ao orçamento</span><span><b>1</b> sem linha de orçamento</span><span><b>2</b> alterações pendentes</span></div>
  </div>
  <div class="nota">{ic("info")}Os itens são a fonte das quantidades do orçamento. Ao confirmar uma alteração, todas as linhas vinculadas ao item são recalculadas.</div>
</main></div></body></html>'''

Path(__file__).with_name("estrutura.html").write_text(html, encoding="utf-8")
print("ok")
