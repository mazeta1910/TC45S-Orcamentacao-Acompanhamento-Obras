"""Gera o HTML do protótipo de indicadores (visão do engenheiro)."""
from pathlib import Path

ORC = 480.0  # orçamento total (R$ mil)
MESES = ["mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez", "jan", "fev", "mar", "abr"]
VP = [2, 6, 11, 17, 24, 31, 39, 47.4, 58, 70, 82, 93]               # % planejado acumulado (fim de cada mês)
I_FIM_PREV, I_FIM_PROJ = 11 + 26/31, 12 + 15/30                    # 26/03/2027 e 15/04/2027
VA = [2, 6, 10.5, 16, 22.5, 29.5, 37, 45.0]                          # % agregado até a data de status
CR = [2.1, 6.2, 10.6, 16.0, 22.3, 29.0, 36.4, 44.1]                  # % custo real

W, H = 1040, 236
ML, MR, MT, MB = 58, 18, 14, 30
PW, PH = W - ML - MR, H - MT - MB
YMAX = 500.0


def x(i):
    return ML + PW * i / (len(MESES) - 1)


def y(v_mil):
    return MT + PH * (1 - v_mil / YMAX)


def caminho(serie):
    pts = serie if isinstance(serie[0], tuple) else list(enumerate(serie))
    return " ".join(f"{'M' if k == 0 else 'L'}{x(i):.1f},{y(p * ORC / 100):.1f}" for k, (i, p) in enumerate(pts))


VP_PTS = list(enumerate(VP)) + [(I_FIM_PREV, 100)]


def vp_em(u):
    for (i0, p0), (i1, p1) in zip(VP_PTS, VP_PTS[1:]):
        if i0 <= u <= i1:
            return p0 + (p1 - p0) * (u - i0) / (i1 - i0)
    return 100


# Projeção: a curva planejada restante, esticada pelo ritmo real (IDP)
U0 = 6 + (45.0 - 39) / (47.4 - 39)
PROJ = [(7 + k * (I_FIM_PROJ - 7) / 24, vp_em(U0 + k * (I_FIM_PREV - U0) / 24)) for k in range(25)]


def br(v, casas=1):
    return f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


grade = ""
for v in range(0, 501, 100):
    grade += (f'<line x1="{ML}" x2="{W-MR}" y1="{y(v):.1f}" y2="{y(v):.1f}" class="grade"/>'
              f'<text x="{ML-8}" y="{y(v)+4:.1f}" class="eixo" text-anchor="end">{v}</text>')
for i, m in enumerate(MESES):
    grade += f'<text x="{x(i):.1f}" y="{H-10}" class="eixo" text-anchor="middle">{m}</text>'
grade += f'<text x="14" y="{MT+PH/2:.0f}" class="eixo" transform="rotate(-90 14 {MT+PH/2:.0f})" text-anchor="middle">R$ mil</text>'

ist = 7  # índice da data de status (out)
xs = x(ist)
vp_s, va_s, cr_s = (s[ist] * ORC / 100 for s in (VP, VA, CR))
marcadores = "".join(f'<circle cx="{x(i):.1f}" cy="{y(p*ORC/100):.1f}" r="3.2" class="pva"/>' for i, p in enumerate(VA))

svg = f'''
<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs><marker id="ponta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="#b26a00"/></marker></defs>
  {grade}
  <rect x="{xs:.1f}" y="{MT}" width="{W-MR-xs:.1f}" height="{PH}" class="futuro"/>
  <line x1="{xs:.1f}" x2="{xs:.1f}" y1="{MT}" y2="{MT+PH}" class="status"/>
  <text x="{xs+6:.1f}" y="{MT+12}" class="rot-status">Data de status · 31/10</text>
  <path d="{caminho(VP_PTS)}" class="lvp"/>
  <path d="{caminho(PROJ)}" class="lproj"/>
  <line x1="{x(I_FIM_PREV):.1f}" x2="{x(I_FIM_PREV):.1f}" y1="{MT}" y2="{MT+PH}" class="fprev"/>
  <line x1="{x(I_FIM_PROJ):.1f}" x2="{x(I_FIM_PROJ):.1f}" y1="{MT}" y2="{MT+PH}" class="fproj"/>
  <line x1="{x(I_FIM_PREV):.1f}" x2="{x(I_FIM_PROJ)-2:.1f}" y1="{y(260):.1f}" y2="{y(260):.1f}" class="atraso" marker-end="url(#ponta)"/>
  <text x="{x(I_FIM_PREV)-6:.1f}" y="{y(260)-6:.1f}" class="rot-atraso" text-anchor="end">término +20 dias</text>
  <text x="{x(I_FIM_PREV)-6:.1f}" y="{y(260)+12:.1f}" class="rot-fim" text-anchor="end">previsto 26/03 · projetado 15/04</text>
  <path d="{caminho(CR)}" class="lcr"/>
  <path d="{caminho(VA)}" class="lva"/>
  {marcadores}
  <g transform="translate({ML+14},{MT+6})">
    <rect width="214" height="92" rx="6" class="caixa"/>
    <text x="10" y="18" class="cx-t">Na data de status</text>
    <circle cx="14" cy="34" r="4" fill="#8a95a1"/><text x="24" y="38" class="cx">Valor planejado</text><text x="204" y="38" class="cx b" text-anchor="end">R$ {br(vp_s)} mil</text>
    <circle cx="14" cy="51" r="4" fill="#17594a"/><text x="24" y="55" class="cx">Valor agregado</text><text x="204" y="55" class="cx b" text-anchor="end">R$ {br(va_s)} mil</text>
    <circle cx="14" cy="68" r="4" fill="#c9861a"/><text x="24" y="72" class="cx">Custo real</text><text x="204" y="72" class="cx b" text-anchor="end">R$ {br(cr_s)} mil</text>
    <text x="10" y="87" class="cx al">Variação de prazo: −R$ {br(vp_s-va_s)} mil</text>
  </g>
</svg>'''

ETAPAS = [
    ("Serviços preliminares", "Obra geral", "02/03", "20/03", 100, 100, "Concluída", "ok"),
    ("Fundação", "Obra geral", "16/03", "15/05", 100, 100, "Concluída", "ok"),
    ("Superestrutura", "Térreo", "11/05", "24/07", 100, 100, "Concluída", "ok"),
    ("Alvenaria", "Térreo", "27/07", "16/10", 100, 86, "Atrasada · 15 dias", "alerta"),
    ("Superestrutura", "1º pavimento", "27/07", "24/10", 100, 94, "Atrasada · 7 dias", "alerta"),
    ("Instalações elétricas", "Obra geral", "01/09", "18/12", 35, 36, "No prazo", "ok"),
    ("Instalações hidrossanitárias", "Obra geral", "01/09", "18/12", 41, 44, "No prazo", "ok"),
    ("Alvenaria", "1º pavimento", "19/10", "11/12", 23, 22, "No prazo", "ok"),
    ("Cobertura", "Cobertura", "23/11", "29/01", 0, 0, "Não iniciada", "neutro"),
]
linhas = ""
for nome, pav, ini, fim, prev, exe, sit, cls in ETAPAS:
    linhas += f'''<tr><td class="b">{nome}</td><td class="m">{pav}</td><td class="n">{ini}</td><td class="n">{fim}</td>
<td><div class="barra"><div class="exe {cls}" style="width:{exe}%"></div><div class="prev" style="left:{prev}%"></div></div></td>
<td class="n"><b>{exe}%</b> <span class="m">/ {prev}%</span></td><td><span class="chip {cls}">{sit}</span></td></tr>'''

ICON = {
    "logo": '<path d="M3 21h18M5 21V8l7-5 7 5v13M9 21v-6h6v6"/>',
    "sino": '<path d="M6 8a6 6 0 1 1 12 0c0 7 3 9 3 9H3s3-2 3-9M10 21a2 2 0 0 0 4 0"/>',
    "ajuda": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7M12 17h.01"/>',
    "baixar": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "filtro": '<path d="M4 5h16l-6 8v6l-4-2v-4z"/>',
    "seta": '<path d="M7 10l5 5 5-5"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    "relogio": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "dir": '<path d="M10 7l5 5-5 5"/>',
}


def ic(nome, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24">{ICON[nome]}</svg>'


import re
_orc = Path(__file__).with_name("orcamento.html").read_text(encoding="utf-8")
aside = re.search(r"<aside>.*?</aside>", _orc, re.S).group(0)
aside = aside.replace("no et sel", "no et").replace("no raiz", "no raiz sel", 1)

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:100%;min-height:100vh}}
body{{font-family:"Segoe UI",Arial,sans-serif;background:#eef1f4;color:#1d2733;font-size:14px}}
.corpo{{display:flex;min-height:calc(100vh - 50px)}}
aside{{width:206px;flex:none;background:#fff;border-right:1px solid #d8dee5;padding:12px 8px}}
aside h3{{font-size:11.5px;text-transform:uppercase;letter-spacing:.05em;color:#66727f;display:flex;align-items:center;padding:0 6px 8px}}
aside h3 .bt{{width:22px;height:22px;margin-left:auto}} aside h3 .bt .ic{{width:13px;height:13px}}
.no{{display:flex;align-items:center;gap:6px;padding:4px 6px;border-radius:5px;font-size:13.5px;color:#33404c}}
.no .ic{{width:15px;height:15px;color:#66727f}} .no .mini-ic{{width:12px;height:12px}}
.raiz{{font-weight:700}} .pav{{font-weight:600;padding-left:8px}}
.et{{padding-left:44px;position:relative}}
.et::before{{content:"";position:absolute;left:33px;top:50%;width:5px;height:5px;border-radius:50%;background:#b8c0c8;transform:translateY(-50%)}}
.raiz.sel{{background:#e3f3ea;color:#17594a}} .raiz.sel .ic{{color:#17594a}}
.ic{{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}}
header{{display:flex;align-items:center;gap:14px;background:#fff;border-bottom:1px solid #d8dee5;padding:0 18px;height:50px}}
.marca{{display:flex;align-items:center;gap:7px;font-weight:700;font-size:15px;color:#17594a}}
.marca .ic{{width:22px;height:22px;color:#17594a}}
.obra{{display:flex;align-items:center;gap:6px;border:1px solid #d8dee5;border-radius:6px;padding:4px 9px;font-weight:600}}
.obra small{{color:#66727f;font-weight:400}}
nav{{display:flex;gap:2px;margin-left:10px;height:100%}}
nav a{{display:flex;align-items:center;padding:0 11px;color:#4f5b67;text-decoration:none;border-bottom:2px solid transparent}}
nav a.at{{color:#17594a;font-weight:600;border-color:#17594a}}
.dir{{margin-left:auto;display:flex;align-items:center;gap:6px}}
.bt{{width:28px;height:28px;border:1px solid #d8dee5;border-radius:6px;display:grid;place-items:center;color:#4f5b67;background:#fff}}
.av{{width:28px;height:28px;border-radius:50%;background:#17594a;color:#fff;display:grid;place-items:center;font-size:11px;font-weight:700}}
main{{flex:1;min-width:0;padding:14px 18px 16px}}
.tit{{display:flex;align-items:center;gap:10px;margin-bottom:12px}}
.tit h1{{font-size:19px;font-weight:700}}
.tit .sub{{color:#66727f;display:flex;align-items:center;gap:5px}}
.sel{{display:flex;align-items:center;gap:5px;border:1px solid #d8dee5;border-radius:6px;padding:3px 8px;background:#fff;color:#4f5b67;font-size:13px}}
.cards{{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-bottom:12px}}
.card{{background:#fff;border:1px solid #d8dee5;border-radius:8px;padding:11px 14px}}
.card .r{{color:#4f5b67;font-size:13px;display:flex;align-items:center;gap:5px}}
.card .r .ic{{width:14px;height:14px;color:#8a95a1}}
.card .v{{font-size:26px;font-weight:700;line-height:1.15;margin:3px 0 2px}}
.card .f{{font-size:12.5px;color:#4f5b67}}
.card .f b{{font-weight:600}}
.alerta-t{{color:#b26a00}} .ok-t{{color:#17794f}}
.pt{{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:5px;vertical-align:1px}}
.mini{{height:6px;background:#e6eaee;border-radius:3px;position:relative;margin:7px 0 5px}}
.mini i{{position:absolute;left:0;top:0;bottom:0;border-radius:3px;background:#17594a}}
.mini u{{position:absolute;top:-3px;bottom:-3px;width:2px;background:#1d2733}}
.painel{{background:#fff;border:1px solid #d8dee5;border-radius:8px;padding:11px 14px;margin-bottom:12px}}
.ph{{display:flex;align-items:center;gap:10px;margin-bottom:4px}}
.ph h2{{font-size:15px;font-weight:700}}
.ph .m{{font-size:12.5px}}
.leg{{margin-left:auto;display:flex;gap:14px;font-size:12.5px;color:#4f5b67}}
.leg span{{display:flex;align-items:center;gap:5px}}
.leg i{{display:inline-block;width:20px;border-top:2.5px solid}}
svg .grade{{stroke:#e6eaee}} svg .eixo{{font-size:11.5px;fill:#66727f}}
svg .lvp{{fill:none;stroke:#8a95a1;stroke-width:2;stroke-dasharray:6 4}}
svg .lva{{fill:none;stroke:#17594a;stroke-width:2.8}}
svg .lproj{{fill:none;stroke:#17594a;stroke-width:2.2;stroke-dasharray:2 4;stroke-linecap:round}}
svg .fprev{{stroke:#8a95a1;stroke-dasharray:3 3}} svg .fproj{{stroke:#b26a00;stroke-dasharray:3 3}}
svg .atraso{{stroke:#b26a00;stroke-width:1.6}} svg .rot-atraso{{font-size:12px;font-weight:700;fill:#b26a00}} svg .rot-fim{{font-size:11px;fill:#66727f}}
svg .lcr{{fill:none;stroke:#c9861a;stroke-width:2}}
svg .pva{{fill:#fff;stroke:#17594a;stroke-width:2}}
svg .futuro{{fill:#f6f8fa}} svg .status{{stroke:#1d2733;stroke-dasharray:3 3}}
svg .rot-status{{font-size:11.5px;fill:#1d2733;font-weight:600}}
svg .caixa{{fill:#fff;stroke:#d8dee5}} svg .cx-t{{font-size:11.5px;font-weight:700;fill:#1d2733}}
svg .cx{{font-size:12px;fill:#4f5b67}} svg .cx.b{{font-weight:700;fill:#1d2733}} svg .cx.al{{font-size:11.5px;font-weight:600;fill:#b26a00}}
table{{width:100%;border-collapse:collapse;font-size:13px}}
th{{text-align:left;font-size:11.5px;text-transform:uppercase;letter-spacing:.04em;color:#66727f;font-weight:600;padding:6px 8px;border-bottom:1px solid #d8dee5}}
td{{padding:5px 8px;border-bottom:1px solid #eef1f4;white-space:nowrap}}
td.b{{font-weight:600}} .m{{color:#66727f}} td.n{{font-variant-numeric:tabular-nums}}
.barra{{position:relative;height:8px;background:#e6eaee;border-radius:4px;width:190px}}
.exe{{position:absolute;left:0;top:0;bottom:0;border-radius:4px;background:#17794f}}
.exe.alerta{{background:#c9861a}} .exe.neutro{{background:#b8c0c8}}
.prev{{position:absolute;top:-4px;bottom:-4px;width:2px;background:#1d2733;margin-left:-1px}}
.chip{{font-size:12px;padding:2px 8px;border-radius:10px;font-weight:600}}
.chip.ok{{background:#e3f3ea;color:#17794f}} .chip.alerta{{background:#fbefd9;color:#9a5b00}} .chip.neutro{{background:#eef1f4;color:#66727f}}
.nota{{font-size:12px;color:#66727f;display:flex;align-items:center;gap:5px;margin-top:7px}}
.nota .ic{{width:13px;height:13px}}
nav .bdg{{margin-left:5px;min-width:17px;height:17px;padding:0 5px;border-radius:9px;background:#c9861a;color:#fff;font-size:11px;font-weight:700;display:inline-grid;place-items:center}}
.aviso{{display:flex;align-items:center;gap:7px;background:#fdf6e9;border:1px solid #f0d9ae;border-radius:8px;padding:7px 12px;margin-bottom:12px;font-size:13px;color:#4f5b67}}
.aviso .ic{{width:16px;height:16px;color:#b26a00}} .aviso b{{color:#9a5b00}}
.aviso .lk{{margin-left:auto;display:flex;align-items:center;gap:2px;color:#17594a;font-weight:600}}
.aviso .lk .ic{{color:#17594a;width:14px;height:14px}}
</style></head><body>
<header>
  <div class="marca">{ic("logo")}Estrutural</div>
  <div class="obra">Sobrado Residencial <small>· Cliente: Silva</small>{ic("seta")}</div>
  <nav><a>Estrutura</a><a>Orçamento</a><a>Cronograma</a><a class="at">Indicadores</a><a>Aprovações<span class="bdg">2</span></a><a>Acessos</a></nav>
  <div class="dir"><div class="bt">{ic("ajuda")}</div><div class="bt">{ic("sino")}</div><div class="av">MS</div></div>
</header>
<div class="corpo">
{aside}
<main>
  <div class="tit"><h1>Indicadores de desempenho</h1>
    <span class="sub">{ic("cal")}Data de status: 31/10/2026 · método do valor agregado</span>
    <div class="dir"><div class="bt" title="Exportar">{ic("baixar")}</div></div>
  </div>
  <div class="aviso">{ic("relogio")}<b>2 apontamentos do canteiro aguardam aprovação</b>(1 com foto) · os indicadores consideram apenas os aprovados
    <span class="lk">Revisar{ic("dir")}</span></div>
  <div class="cards">
    <div class="card"><div class="r">Índice de prazo (IDP) {ic("info")}</div>
      <div class="v alerta-t">0,95</div>
      <div class="f"><span class="pt" style="background:#c9861a"></span><b>Atenção:</b> ritmo 5% abaixo do planejado</div></div>
    <div class="card"><div class="r">Índice de custo (IDC) {ic("info")}</div>
      <div class="v ok-t">1,02</div>
      <div class="f"><span class="pt" style="background:#17794f"></span><b>Dentro do custo:</b> cada R$ 1,00 gasto rende R$ 1,02</div></div>
    <div class="card"><div class="r">Avanço físico acumulado</div>
      <div class="v">45%</div>
      <div class="mini"><i style="width:45%"></i><u style="left:47.4%"></u></div>
      <div class="f">Previsto para a data: <b>47%</b></div></div>
    <div class="card"><div class="r">Término projetado {ic("info")}</div>
      <div class="v alerta-t">15/04/2027</div>
      <div class="f">Previsto: <b>26/03/2027</b><br><span class="alerta-t"><b>atraso de 20 dias</b></span> no ritmo atual</div></div>
    <div class="card"><div class="r">Custo estimado no término {ic("info")}</div>
      <div class="v">R$ 470,6 mil</div>
      <div class="f">Orçado: <b>R$ 480,0 mil</b><br>economia prevista de R$ 9,4 mil</div></div>
  </div>
  <div class="painel">
    <div class="ph"><h2>Curva de desempenho</h2><span class="m">valores acumulados · mar/2026 a abr/2027</span>
      <div class="leg"><span><i style="border-color:#8a95a1;border-top-style:dashed"></i>Valor planejado</span>
        <span><i style="border-color:#17594a"></i>Valor agregado</span><span><i style="border-color:#c9861a"></i>Custo real</span><span><i style="border-color:#17594a;border-top-style:dotted"></i>Projeção no ritmo atual</span></div></div>
    {svg}
  </div>
  <div class="painel" style="margin-bottom:0">
    <div class="ph"><h2>Avanço por etapa</h2><span class="m">executado (barra) e previsto para a data (marca)</span></div>
    <table><tr><th>Etapa</th><th>Pavimento</th><th>Início previsto</th><th>Fim previsto</th><th>Avanço</th><th>Executado / previsto</th><th>Situação</th></tr>
    {linhas}</table>
    <div class="nota">{ic("info")}Valores derivados dos apontamentos do canteiro aprovados pelo engenheiro; nenhum índice é lançado manualmente.</div>
  </div>
</main></div></body></html>'''

Path(__file__).with_name("indicadores.html").write_text(html, encoding="utf-8")
print("ok")
