"""Gera o HTML do protótipo do portal de acompanhamento (visão do cliente, celular)."""
from pathlib import Path

ICON = {
    "logo": '<path d="M3 21h18M5 21V8l7-5 7 5v13M9 21v-6h6v6"/>',
    "olho": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "casa": '<path d="M3 11l9-7 9 7M5 10v10h14V10"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    "moeda": '<circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.5-1-1.6-1.5-3-1.5-1.7 0-3 .8-3 2s1.3 1.7 3 2 3 .8 3 2-1.3 2-3 2c-1.4 0-2.5-.5-3-1.5M12 6v2M12 16v2"/>',
    "check": '<path d="M6 12l4 4 8-9"/>',
    "relogio": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "novo": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/>',
    "chave": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3"/>',
}


def ic(nome, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24">{ICON[nome]}</svg>'


def status_bar():
    return '<div class="sb"><b>9:41</b><span class="sbi"><i></i><i></i><i></i><em></em></span></div>'


def topo(sub):
    return (f'<div class="top"><div class="marca">{ic("logo")}</div><div><b>Sobrado Residencial</b><small>{sub}</small></div>'
            f'<span class="ro">{ic("olho")}somente leitura</span></div>')


def nav(ativo):
    itens = [("casa", "Início", "a"), ("cal", "Cronograma", "b"), ("moeda", "Orçamento", "c")]
    return "<nav>" + "".join(
        f'<div class="{"at" if n == ativo else ""}" role="button" data-ir="{alvo}">{ic(i)}<span>{n}</span></div>'
        for i, n, alvo in itens
    ) + "</nav>"


BDI = 0.245
# (nome para o cliente, custo direto, % executado): deve coincidir com GRUPOS de
# gerar_orcamento.py e com o avanço por etapa de gerar_indicadores.py
ETAPAS = [
    ("Preparação do terreno", 14819.00, 100),
    ("Fundação", 38190.00, 100),
    ("Estrutura do térreo", 46000.00, 100),
    ("Estrutura do 1º andar", 42000.00, 94),
    ("Paredes do térreo", 12929.52, 86),
    ("Instalações elétricas", 26000.00, 36),
    ("Instalações de água e esgoto", 26000.00, 44),
    ("Paredes do 1º andar", 14000.00, 22),
    ("Telhado", 42570.00, 0),
    ("Acabamentos do térreo", 64531.48, 0),
    ("Acabamentos do 1º andar", 58500.00, 0),
]
PRECO = [round(cd * (1 + BDI), 2) for _, cd, _ in ETAPAS]
TOTAL = sum(PRECO)
EXEC = sum(p * pct / 100 for p, (_, _, pct) in zip(PRECO, ETAPAS))
PCT = round(100 * EXEC / TOTAL)


def br(v, casas=2):
    return f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


R, C = 46, 2 * 3.14159 * 46
anel = (f'<svg class="anel" viewBox="0 0 110 110"><circle cx="55" cy="55" r="{R}" class="trilho"/>'
        f'<circle cx="55" cy="55" r="{R}" class="prog" stroke-dasharray="{C*PCT/100:.1f} {C:.1f}" transform="rotate(-90 55 55)"/>'
        f'<text x="55" y="58" text-anchor="middle" class="anel-v">{PCT}%</text><text x="55" y="76" text-anchor="middle" class="anel-r">concluída</text></svg>')

NOVIDADES = [
    ("sáb.", "31/10", "Paredes do térreo", "mais 42 m² de paredes levantadas"),
    ("qui.", "29/10", "Estrutura do 1º andar", "lajes e vigas quase prontas"),
    ("qua.", "28/10", "Instalações elétricas", "eletrodutos e caixas de luz do térreo"),
]
nov = "".join(
    f'<div class="nv"><span class="dt"><em>{dia}</em>{data}</span><div><b>{t}</b><small>{s}</small></div></div>'
    for dia, data, t, s in NOVIDADES
)

tela1 = f'''<div class="fone" data-tela="a">{status_bar()}{topo("Olá, Ana")}
<div class="cont">
  <div class="card and">{anel}<div><h3>Sua obra está quase na metade</h3>
    <p>Atualizado no <b>sábado, 31/10/2026</b><br>por Carlos, mestre de obras</p></div></div>
  <div class="card"><h4>{ic("novo")}O que mudou nesta semana</h4>{nov}</div>
  <div class="card"><h4>{ic("moeda")}Orçamento da obra</h4>
    <div class="lin"><span>Valor contratado</span><b>R$ {br(TOTAL)}</b></div>
    <div class="bar"><i style="width:{PCT}%"></i></div>
    <div class="lin pq"><span><i class="pt"></i>Já executado <b>R$ {br(EXEC/1000, 1)} mil</b></span><span>Falta <b>R$ {br((TOTAL-EXEC)/1000, 1)} mil</b></span></div>
  </div>
</div>{nav("Início")}</div>'''

CONCL = [n for n, _, p in ETAPAS if p == 100]
ANDA = [(n, p) for n, _, p in ETAPAS if 0 < p < 100]
PROX = [n for n, _, p in ETAPAS if p == 0] + ["Entrega das chaves"]

tl = '<div class="sec ok">Concluídas</div>'
tl += "".join(f'<div class="tl ok"><span class="pto">{ic("check")}</span><b>{n}</b></div>' for n in CONCL)
tl += '<div class="sec and">Em andamento</div>'
tl += "".join(f'<div class="tl and"><span class="pto">{ic("relogio")}</span><div class="tl-c"><div class="tl-t"><b>{n}</b><em>{p}%</em></div>'
              f'<div class="bar f"><i style="width:{p}%"></i></div></div></div>' for n, p in ANDA)
tl += '<div class="sec px">Próximas etapas</div>'
tl += "".join(f'<div class="tl px"><span class="pto">{ic("chave") if n.startswith("Entrega") else ""}</span><b>{n}</b></div>' for n in PROX)

tela2 = f'''<div class="fone" data-tela="b">{status_bar()}{topo("Cronograma da obra")}
<div class="cont"><p class="sub">Todas as etapas da sua obra, da fundação à entrega das chaves.</p><div class="linha">{tl}</div></div>{nav("Cronograma")}</div>'''


def situacao(pct):
    if pct == 100:
        return "ok", "concluída"
    if pct:
        return "em", f"{pct}% executado"
    return "px", "a iniciar"


oe = ""
for (nome, _, pct), preco in zip(ETAPAS, PRECO):
    cls, txt = situacao(pct)
    oe += (f'<div class="oe {cls}"><div class="oe-t"><b>{nome}</b><span>R$ {br(preco)}</span></div>'
           f'<div class="oe-s"><div class="bar f"><i style="width:{pct}%"></i></div><small>{txt}</small></div></div>')

tela3 = f'''<div class="fone" data-tela="c">{status_bar()}{topo("Orçamento da obra")}
<div class="cont">
  <div class="card res"><div class="lin"><span>Valor contratado</span><b>R$ {br(TOTAL)}</b></div>
    <div class="bar"><i style="width:{PCT}%"></i></div>
    <div class="dois"><div><small><i class="pt"></i>Já executado ({PCT}%)</small><b>R$ {br(EXEC)}</b></div>
    <div><small>Falta executar</small><b>R$ {br(TOTAL-EXEC)}</b></div></div>
  </div>
  <div class="card lista"><h4>{ic("moeda")}Quanto custa cada etapa</h4>{oe}</div>
  <p class="obs">Valores com materiais, mão de obra, impostos e administração da construtora.</p>
</div>{nav("Orçamento")}</div>'''

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:100%;min-height:100vh}}
body{{font-family:"Segoe UI",Arial,sans-serif;background:#fff;color:#1d2733;font-size:14px;padding:24px 20px;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.ic{{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}}
.palco{{display:flex;align-items:center;justify-content:center;gap:40px}}
.passo{{display:flex;flex-direction:column;align-items:center;gap:8px}}
.passo h4{{font-size:19px;color:#33404c;display:flex;align-items:center;gap:9px}}
.passo h4 span{{width:30px;height:30px;border-radius:50%;background:#17594a;color:#fff;display:grid;place-items:center;font-size:17px;line-height:1;padding-bottom:3px;box-sizing:border-box}}
.passo h4 .ic{{width:22px;height:22px;color:#17594a}}
.fone{{width:340px;height:700px;border:9px solid #1d2733;border-radius:34px;background:#eef1f4;overflow:hidden;display:flex;flex-direction:column}}
.sb{{display:flex;justify-content:space-between;align-items:center;padding:6px 18px 4px;font-size:12px;background:#fff}}
.sbi{{display:flex;gap:3px;align-items:flex-end}} .sbi i{{width:3px;background:#1d2733;border-radius:1px}}
.sbi i:nth-child(1){{height:5px}} .sbi i:nth-child(2){{height:8px}} .sbi i:nth-child(3){{height:11px}}
.sbi em{{width:20px;height:10px;border:1.5px solid #1d2733;border-radius:3px;margin-left:5px;background:linear-gradient(90deg,#1d2733 70%,transparent 70%)}}
.top{{display:flex;align-items:center;gap:10px;background:#fff;padding:8px 14px 10px;border-bottom:1px solid #d8dee5}}
.top b{{display:block;font-size:14.5px;white-space:nowrap}} .top small{{font-size:12px;color:#66727f}}
.marca{{width:32px;height:32px;border-radius:8px;background:#17594a;color:#fff;display:grid;place-items:center}}
.marca .ic{{width:19px;height:19px}}
.ro{{margin-left:auto;display:flex;align-items:center;gap:3px;font-size:10px;color:#4f5b67;background:#eef1f4;border-radius:10px;padding:3px 7px;white-space:nowrap}}
.ro .ic{{width:13px;height:13px}}
.cont{{flex:1;padding:12px 14px;overflow:auto}}
.card{{background:#fff;border:1px solid #d8dee5;border-radius:12px;padding:11px 13px;margin-bottom:10px}}
.card h4{{font-size:13px;display:flex;align-items:center;gap:6px;color:#33404c;margin-bottom:7px}}
.card h4 .ic{{width:15px;height:15px;color:#17594a}}
.and{{display:flex;align-items:center;gap:12px}}
.anel{{width:104px;height:104px;flex:none}}
.trilho{{fill:none;stroke:#e6eaee;stroke-width:11}} .prog{{fill:none;stroke:#17794f;stroke-width:11;stroke-linecap:round}}
.anel-v{{font-size:25px;font-weight:700;fill:#1d2733}} .anel-r{{font-size:11px;fill:#66727f}}
.and h3{{font-size:15.5px;line-height:1.25;margin-bottom:5px}} .and p{{font-size:12.5px;color:#4f5b67;line-height:1.4}}
.nv{{display:flex;gap:9px;padding:6px 0;border-top:1px solid #eef1f4}} .nv:first-of-type{{border-top:0}}
.dt{{display:flex;flex-direction:column;align-items:center;font-size:11.5px;font-weight:700;color:#17594a;background:#e3f3ea;border-radius:6px;padding:3px 7px;height:fit-content;line-height:1.15;min-width:42px}}
.dt em{{font-style:normal;font-size:10px;font-weight:600;opacity:.85}}
.nv b{{display:block;font-size:13.5px}} .nv small{{font-size:12px;color:#66727f}}
.lin{{display:flex;justify-content:space-between;align-items:baseline;font-size:13px;color:#4f5b67}}
.lin b{{font-size:16px;color:#1d2733}}
.bar{{height:9px;background:#e6eaee;border-radius:5px;margin:8px 0 6px;position:relative;overflow:hidden}}
.bar i{{position:absolute;left:0;top:0;bottom:0;background:#17794f;border-radius:5px}}
.lin.pq{{font-size:12px}} .lin.pq b{{font-size:12.5px}}
.pt{{display:inline-block;width:8px;height:8px;border-radius:50%;background:#17794f;margin-right:4px}}
nav{{display:grid;grid-template-columns:repeat(3,1fr);background:#fff;border-top:1px solid #d8dee5;padding:7px 8px 12px;font-size:11px;color:#66727f}}
nav div{{display:flex;flex-direction:column;align-items:center;gap:2px;cursor:pointer}} nav .ic{{width:19px;height:19px}}
nav .at{{color:#17594a;font-weight:700}}
.sub{{font-size:12.5px;color:#66727f;margin:0 2px 2px}}
.linha{{position:relative;padding-left:4px}}
.linha::before{{content:"";position:absolute;left:15px;top:28px;bottom:14px;width:2px;background:#d8dee5}}
.sec{{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;margin:5px 0 3px 34px}}
.sec.ok{{color:#17794f}} .sec.and{{color:#9a5b00}} .sec.px{{color:#66727f}}
.tl{{display:flex;align-items:center;gap:10px;padding:2px 0;position:relative}}
.pto{{width:24px;height:24px;border-radius:50%;display:grid;place-items:center;flex:none;z-index:1;border:2px solid #d8dee5;background:#fff;color:#8a95a1}}
.pto .ic{{width:13px;height:13px;stroke-width:2.6}}
.tl.ok .pto{{background:#17794f;border-color:#17794f;color:#fff}}
.tl.and .pto{{background:#fff;border-color:#c9861a;color:#c9861a}}
.tl b{{font-size:13.5px;font-weight:600}} .tl.px b{{color:#66727f;font-weight:500}} .tl.ok b{{color:#33404c;font-weight:500}}
.tl-c{{flex:1;background:#fff;border:1px solid #d8dee5;border-radius:9px;padding:3px 9px}}
.tl-t{{display:flex;justify-content:space-between}} .tl-t em{{font-style:normal;font-weight:700;font-size:13px}}
.bar.f{{height:6px;margin:4px 0 2px}} .bar.f i{{background:#c9861a}}
.res{{padding-bottom:9px}} .res .bar{{margin:7px 0 8px}}
.dois{{display:grid;grid-template-columns:1fr 1fr;gap:8px}} .dois div+div{{text-align:right}}
.dois small{{display:block;font-size:11px;color:#66727f}} .dois b{{font-size:13.5px}}
.lista{{padding:9px 12px 5px}} .lista h4{{margin-bottom:3px}}
.oe{{padding:2px 0 1px;border-top:1px solid #eef1f4}} .oe:first-of-type{{border-top:0}}
.oe-t{{display:flex;justify-content:space-between;align-items:baseline;gap:8px;font-size:12.5px;white-space:nowrap}}
.oe-t b{{font-weight:600}} .oe-t span{{font-weight:600;font-variant-numeric:tabular-nums}}
.oe-s{{display:flex;align-items:center;gap:8px}} .oe-s .bar{{flex:1;height:5px;margin:3px 0 1px}}
.oe-s small{{font-size:10.5px;color:#8a95a1;width:80px;flex:none;text-align:right;white-space:nowrap}}
.oe.ok .bar i{{background:#17794f}} .oe.ok small{{color:#17794f}} .oe.em small{{color:#9a5b00}}
.obs{{font-size:11px;color:#66727f;text-align:center;margin-top:-2px}}
.dica{{position:fixed;bottom:16px;left:50%;transform:translateX(-50%);background:#1d2733;color:#fff;font-size:13px;padding:8px 14px;border-radius:20px;opacity:.9;pointer-events:none;z-index:5}}
.titulo-demo{{font-size:15px;color:#66727f;margin-bottom:10px;text-align:center}}
body:not(.export) .passo h4{{display:none}}
body:not(.export) .passo{{display:none}}
body:not(.export) .passo.ativa{{display:flex}}
body.export .dica,body.export .titulo-demo{{display:none}}
</style></head><body>
<p class="titulo-demo">Portal do cliente · clique nas abas para navegar</p>
<div class="palco" id="palco">
  <div class="passo ativa" data-passo="a"><h4><span>a</span>{ic("casa")}Início</h4>{tela1}</div>
  <div class="passo" data-passo="b"><h4><span>b</span>{ic("cal")}Cronograma</h4>{tela2}</div>
  <div class="passo" data-passo="c"><h4><span>c</span>{ic("moeda")}Orçamento</h4>{tela3}</div>
</div>
<div class="dica">Use as abas Início, Cronograma e Orçamento</div>
<script>
(function(){{
  if (new URLSearchParams(location.search).has('export')) {{ document.body.classList.add('export'); return; }}
  const palco = document.getElementById('palco');
  const passos = [...palco.querySelectorAll('.passo')];
  function ir(id){{
    passos.forEach(p => p.classList.toggle('ativa', p.dataset.passo === id));
  }}
  ir('a');
  palco.addEventListener('click', e => {{
    const alvo = e.target.closest('[data-ir]');
    if (alvo) ir(alvo.dataset.ir);
  }});
}})();
</script>
</body></html>'''

Path(__file__).with_name("portal.html").write_text(html, encoding="utf-8")
print("ok")
