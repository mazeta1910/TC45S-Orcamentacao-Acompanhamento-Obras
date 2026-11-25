"""Gera o HTML do protótipo de orçamento com vínculo visível (visão do engenheiro)."""
from pathlib import Path

BDI = 0.245


def br(v, casas=2):
    return f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


ICON = {
    "logo": '<path d="M3 21h18M5 21V8l7-5 7 5v13M9 21v-6h6v6"/>',
    "sino": '<path d="M6 8a6 6 0 1 1 12 0c0 7 3 9 3 9H3s3-2 3-9M10 21a2 2 0 0 0 4 0"/>',
    "ajuda": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7M12 17h.01"/>',
    "baixar": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "subir": '<path d="M12 20V9M7 14l5-5 5 5M5 4h14"/>',
    "mais": '<path d="M12 5v14M5 12h14"/>',
    "seta": '<path d="M7 10l5 5 5-5"/>',
    "dir": '<path d="M10 7l5 5-5 5"/>',
    "busca": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
    "elo": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "semelo": '<path d="M10 14a4 4 0 0 0 5.7 0l1-1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7M4 4l16 16"/>',
    "cadeado": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "pasta": '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "camada": '<path d="M12 3l9 5-9 5-9-5zM3 13l9 5 9-5"/>',
    "pontos": '<circle cx="12" cy="5" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="12" cy="19" r="1"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
}


def ic(nome, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24">{ICON[nome]}</svg>'


# Estrutura da obra (árvore)
ARVORE = [
    ("Obra geral", ["Serviços preliminares", "Fundação", "Instalações elétricas", "Instalações hidrossanitárias"]),
    ("Térreo", ["Superestrutura", "Alvenaria", "Revestimentos"]),
    ("1º pavimento", ["Superestrutura", "Alvenaria", "Revestimentos"]),
    ("Cobertura", ["Cobertura"]),
]
arv = f'<div class="no raiz">{ic("pasta")}Sobrado Residencial</div>'
for pav, etapas in ARVORE:
    arv += f'<div class="no pav">{ic("seta","ic mini-ic")}{ic("camada")}{pav}</div>'
    for e in etapas:
        sel = " sel" if (pav, e) == ("Térreo", "Alvenaria") else ""
        arv += f'<div class="no et{sel}">{e}</div>'

# Linhas detalhadas
# (descrição, fonte, item de origem | None, local, un, quantidade, conversão, custo unitário, destaque)
PRELIM = [
    ("Instalações provisórias de canteiro", "Cotação · Construtora · 05/03/2026", None, None, "vb", 1, None, 8500.00, False),
    ("Locação convencional de obra com gabarito", "SINAPI 99059 · ref. 09/2026", "Gabarito de locação", "Obra geral › Serviços preliminares", "m", 142.00, None, 44.50, False),
]
ALV = [
    ("Alvenaria de vedação com blocos cerâmicos 9×19×19 cm", "SINAPI 103328 · ref. 09/2026", "Alvenaria de vedação", "Térreo › Alvenaria", "m²", 120.00, None, 68.40, True),
    ("Bloco cerâmico de vedação 9×19×19 cm (fornecimento)", "Cotação · Cerâmica Paraná · 12/10/2026", "Alvenaria de vedação", "Térreo › Alvenaria", "mil", 3.00, "120,00 m² × 0,025", 1250.00, True),
    ("Verga pré-moldada para portas e janelas", "SINAPI 93182 · ref. 09/2026", "Vergas e contravergas", "Térreo › Alvenaria", "m", 18.40, None, 52.80, False),
]


def total(linhas):
    return sum(q * c for *_, q, _, c, _ in linhas)


def linhas_html(linhas):
    h = ""
    for desc, fonte, item, local, un, q, conv, c, dest in linhas:
        cls = ' class="dest"' if dest else ""
        if item:
            badge = '<span class="badge">2 linhas</span>' if dest else ""
            origem = f'<div class="orig">{ic("elo","ic elo")}<div><b>{item}</b>{badge}<small>{local}</small></div></div>'
            quant = f'<div class="q">{ic("cadeado","ic cad")}{br(q)}</div>' + (f'<small class="conv">{conv}</small>' if conv else "")
        else:
            origem = f'<div class="orig avulsa">{ic("semelo","ic elo")}<div><b>Lançamento direto</b><small>fora da propagação</small></div></div>'
            quant = f'<div class="q">{br(q)}</div>'
        tag = "cot" if fonte.startswith("Cotação") else "sin"
        h += f'''<tr{cls}><td class="desc">{desc}<small><span class="tag {tag}">{fonte.split(" ·")[0]}</span>{fonte.split("·",1)[1]}</small></td>
<td>{origem}</td><td class="c">{un}</td><td class="n">{quant}</td><td class="n">{br(c)}</td><td class="n b">{br(q*c)}</td>
<td class="c"><span class="kb">{ic("pontos")}</span></td></tr>'''
    return h


t_prelim, t_alv = total(PRELIM), total(ALV)
GRUPOS = [
    ("Obra geral", "Serviços preliminares", t_prelim, PRELIM),
    ("Obra geral", "Fundação", 38190.00, None),
    ("Obra geral", "Instalações elétricas", 26000.00, None),
    ("Obra geral", "Instalações hidrossanitárias", 26000.00, None),
    ("Térreo", "Superestrutura", 46000.00, None),
    ("Térreo", "Alvenaria", t_alv, ALV),
    ("Térreo", "Revestimentos", 64531.48, None),
    ("1º pavimento", "Superestrutura", 42000.00, None),
    ("1º pavimento", "Alvenaria", 14000.00, None),
    ("1º pavimento", "Revestimentos", 58500.00, None),
    ("Cobertura", "Cobertura", 42570.00, None),
]
corpo = ""
for pav, et, sub, det in GRUPOS:
    seta = ic("seta", "ic g") if det else ic("dir", "ic g")
    n = f"{len(det)} linhas" if det else ""
    corpo += f'<tr class="grupo{" aberto" if det else ""}"><td colspan="5">{seta}<span class="m">{pav} ›</span> <b>{et}</b> <span class="m cnt">{n}</span></td><td class="n b">{br(sub)}</td><td></td></tr>'
    if det:
        corpo += linhas_html(det)

custo_direto = sum(g[2] for g in GRUPOS)
bdi = custo_direto * BDI
preco = custo_direto + bdi

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:100%;min-height:100vh}}
body{{font-family:"Segoe UI",Arial,sans-serif;background:#eef1f4;color:#1d2733;font-size:14px}}
.ic{{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}}
header{{display:flex;align-items:center;gap:14px;background:#fff;border-bottom:1px solid #d8dee5;padding:0 18px;height:50px}}
.marca{{display:flex;align-items:center;gap:7px;font-weight:700;font-size:15px;color:#17594a}}
.marca .ic{{width:22px;height:22px}}
.obra{{display:flex;align-items:center;gap:6px;border:1px solid #d8dee5;border-radius:6px;padding:4px 9px;font-weight:600}}
.obra small{{color:#66727f;font-weight:400}}
nav{{display:flex;gap:2px;margin-left:10px;height:100%}}
nav a{{display:flex;align-items:center;padding:0 11px;color:#4f5b67;border-bottom:2px solid transparent}}
nav a.at{{color:#17594a;font-weight:600;border-color:#17594a}}
nav .bdg{{margin-left:5px;min-width:17px;height:17px;padding:0 5px;border-radius:9px;background:#c9861a;color:#fff;font-size:11px;font-weight:700;display:inline-grid;place-items:center}}
.dir{{margin-left:auto;display:flex;align-items:center;gap:6px}}
.bt{{width:28px;height:28px;border:1px solid #d8dee5;border-radius:6px;display:grid;place-items:center;color:#4f5b67;background:#fff}}
.bt.pri{{background:#17594a;border-color:#17594a;color:#fff}}
.av{{width:28px;height:28px;border-radius:50%;background:#17594a;color:#fff;display:grid;place-items:center;font-size:11px;font-weight:700}}
.corpo{{display:flex;min-height:calc(100vh - 50px)}}
aside{{width:206px;flex:none;background:#fff;border-right:1px solid #d8dee5;padding:12px 8px}}
aside h3{{font-size:11.5px;text-transform:uppercase;letter-spacing:.05em;color:#66727f;display:flex;align-items:center;padding:0 6px 8px}}
aside h3 .bt{{width:22px;height:22px;margin-left:auto}} aside h3 .bt .ic{{width:13px;height:13px}}
.no{{display:flex;align-items:center;gap:6px;padding:4px 6px;border-radius:5px;font-size:13.5px;color:#33404c}}
.no .ic{{width:15px;height:15px;color:#66727f}} .no .mini-ic{{width:12px;height:12px}}
.raiz{{font-weight:700}} .pav{{font-weight:600;padding-left:8px}}
.et{{padding-left:44px;position:relative}}
.et::before{{content:"";position:absolute;left:33px;top:50%;width:5px;height:5px;border-radius:50%;background:#b8c0c8;transform:translateY(-50%)}}
.et.sel{{background:#e3f3ea;color:#17594a;font-weight:600}} .et.sel::before{{background:#17594a}}
main{{flex:1;padding:14px 16px 0;min-width:0}}
.tit{{display:flex;align-items:center;gap:10px;margin-bottom:10px}}
.tit h1{{font-size:19px;font-weight:700}}
.chip{{font-size:12px;padding:3px 9px;border-radius:10px;background:#e8edf2;color:#33404c;font-weight:600}}
.busca{{display:flex;align-items:center;gap:6px;border:1px solid #d8dee5;border-radius:6px;padding:4px 8px;background:#fff;color:#8a95a1;font-size:13px;width:180px}}
.busca .ic{{width:14px;height:14px}}
.leg{{display:flex;gap:16px;font-size:12.5px;color:#4f5b67;margin-bottom:8px}}
.leg span{{display:flex;align-items:center;gap:5px}} .leg .ic{{width:14px;height:14px}}
.painel{{background:#fff;border:1px solid #d8dee5;border-radius:8px;overflow:hidden}}
table{{width:100%;border-collapse:collapse;font-size:13px}}
th{{text-align:left;font-size:11.5px;text-transform:uppercase;letter-spacing:.04em;color:#66727f;font-weight:600;padding:7px 8px;border-bottom:1px solid #d8dee5;background:#f8fafb}}
th.n,td.n{{text-align:right;font-variant-numeric:tabular-nums}} th.c,td.c{{text-align:center}}
td{{padding:6px 8px;border-bottom:1px solid #eef1f4;vertical-align:middle}}
td small{{display:block;font-size:11.5px;color:#66727f;margin-top:1px}}
.b{{font-weight:700}} .m{{color:#66727f}}
tr.grupo td{{background:#f8fafb;font-size:13px;padding:6px 8px}}
tr.grupo .g{{width:13px;height:13px;color:#66727f;vertical-align:-2px;margin-right:4px}}
tr.grupo.aberto td{{background:#f1f4f7}}
.cnt{{font-size:12px;margin-left:4px}}
td.desc{{max-width:300px}}
.tag{{font-size:10.5px;font-weight:700;padding:0 5px;border-radius:3px;margin-right:4px}}
.tag.sin{{background:#e3ecf7;color:#2b5797}} .tag.cot{{background:#fbefd9;color:#9a5b00}}
.orig{{display:flex;gap:6px;align-items:flex-start}}
.orig b{{font-weight:600;font-size:12.5px}} .orig .elo{{width:15px;height:15px;color:#17594a;margin-top:2px}}
.orig.avulsa .elo{{color:#a0522d}} .orig.avulsa b{{color:#a0522d}}
.badge{{font-size:10.5px;font-weight:700;background:#17594a;color:#fff;border-radius:8px;padding:0 6px;margin-left:5px}}
.q{{display:inline-flex;align-items:center;gap:4px}} .cad{{width:12px;height:12px;color:#8a95a1}}
.conv{{font-size:11px!important}}
tr.dest td{{background:#f0f8f3}} tr.dest td:first-child{{box-shadow:inset 3px 0 0 #17594a}}
.kb{{color:#8a95a1}} .kb .ic{{width:15px;height:15px}}
.rodape{{display:flex;align-items:stretch;gap:0;border-top:1px solid #d8dee5;background:#f8fafb}}
.rodape div{{padding:9px 16px;border-right:1px solid #e1e6eb}}
.rodape small{{display:block;font-size:11.5px;color:#66727f}}
.rodape b{{font-size:16px;font-variant-numeric:tabular-nums}}
.rodape .final{{margin-left:auto;background:#17594a;color:#fff;border:0}}
.rodape .final small{{color:#cfe6dc}} .rodape .final b{{font-size:19px}}
.nota{{font-size:12px;color:#66727f;display:flex;align-items:center;gap:5px;padding:8px 2px 12px}}
.nota .ic{{width:13px;height:13px}}
</style></head><body>
<header>
  <div class="marca">{ic("logo")}Estrutural</div>
  <div class="obra">Sobrado Residencial <small>· Cliente: Silva</small>{ic("seta")}</div>
  <nav><a>Estrutura</a><a class="at">Orçamento</a><a>Cronograma</a><a>Indicadores</a><a>Aprovações<span class="bdg">2</span></a><a>Acessos</a></nav>
  <div class="dir"><div class="bt">{ic("ajuda")}</div><div class="bt">{ic("sino")}</div><div class="av">MS</div></div>
</header>
<div class="corpo">
<aside><h3>Estrutura da obra<span class="bt">{ic("mais")}</span></h3>{arv}</aside>
<main>
  <div class="tit"><h1>Orçamento</h1><span class="chip">SINAPI PR · ref. 09/2026</span><span class="chip">BDI 24,50%</span>
    <div class="dir"><div class="busca">{ic("busca")}Buscar linha ou item</div>
      <div class="bt" title="Importar quantitativos">{ic("subir")}</div><div class="bt" title="Exportar">{ic("baixar")}</div>
      <div class="bt pri" title="Nova linha">{ic("mais")}</div></div></div>
  <div class="leg"><span style="color:#17594a">{ic("elo")}vinculada a item do projeto</span>
    <span style="color:#a0522d">{ic("semelo")}lançamento direto</span>
    <span>{ic("cadeado","ic cad")}quantidade herdada do item</span></div>
  <div class="painel">
    <table><tr><th>Descrição e fonte do preço</th><th>Origem do quantitativo</th><th class="c">Un.</th><th class="n">Quant.</th><th class="n">Unit. (R$)</th><th class="n">Total (R$)</th><th></th></tr>
    {corpo}</table>
    <div class="rodape">
      <div><small>Custo direto</small><b>R$ {br(custo_direto)}</b></div>
      <div><small>BDI (24,50%)</small><b>R$ {br(bdi)}</b></div>
      <div class="final"><small>Preço final da obra</small><b>R$ {br(preco)}</b></div>
    </div>
  </div>
  <div class="nota">{ic("info")}Ao corrigir o quantitativo de um item, todas as linhas vinculadas a ele são recalculadas em uma única transação.</div>
</main></div></body></html>'''

Path(__file__).with_name("orcamento.html").write_text(html, encoding="utf-8")
print("custo direto", br(custo_direto), "bdi", br(bdi), "preco", br(preco), "alv", br(t_alv), "prelim", br(t_prelim))
