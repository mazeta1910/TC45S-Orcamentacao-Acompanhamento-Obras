"""Gera a demo clicável dos três cenários do estudo de caso (visão do engenheiro).

Uso na defesa: abrir prototipos/demo/demo-cenarios.html e percorrer os cenários.
"""
from pathlib import Path

BDI = 0.245
FATOR_MIL = 0.025  # m² → milheiro
ALV_ANTES = 120.0
ALV_DEPOIS = 135.0
UNIT_ASSENT = 68.40
UNIT_BLOCO = 1250.00
UNIT_ESQ_ANTES = 890.00
UNIT_ESQ_DEPOIS = 1120.00
Q_ESQ = 8.0

# Totais das demais etapas (fixos, sem alvenaria do térreo nem esquadria)
BASE_SEM_ALV_ESQ = (
    14819.00  # prelim
    + 38190.00  # fundação
    + 26000.00  # elétricas
    + 26000.00  # hidro
    + 46000.00  # superestrutura térreo
    + 64531.48  # revestimentos térreo
    + 42000.00  # superestrutura 1º
    + 14000.00  # alvenaria 1º
    + 58500.00  # revestimentos 1º
    + 42570.00  # cobertura
)


def br(v, casas=2):
    return f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


ICON = {
    "logo": '<path d="M3 21h18M5 21V8l7-5 7 5v13M9 21v-6h6v6"/>',
    "sino": '<path d="M6 8a6 6 0 1 1 12 0c0 7 3 9 3 9H3s3-2 3-9M10 21a2 2 0 0 0 4 0"/>',
    "ajuda": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7M12 17h.01"/>',
    "mais": '<path d="M12 5v14M5 12h14"/>',
    "seta": '<path d="M7 10l5 5 5-5"/>',
    "dir": '<path d="M10 7l5 5-5 5"/>',
    "busca": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
    "elo": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "semelo": '<path d="M10 14a4 4 0 0 0 5.7 0l1-1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7M4 4l16 16"/>',
    "cadeado": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "pasta": '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "camada": '<path d="M12 3l9 5-9 5-9-5zM3 13l9 5 9-5"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    "check": '<path d="M5 12l5 5 9-10"/>',
    "lapis": '<path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
    "alerta": '<path d="M12 3l10 18H2zM12 10v5M12 18h.01"/>',
    "voltar": '<path d="M15 6l-6 6 6 6"/>',
}


def ic(nome, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24">{ICON[nome]}</svg>'


def tot_alv(q):
    mil = q * FATOR_MIL
    return q * UNIT_ASSENT + mil * UNIT_BLOCO + 18.40 * 52.80


def tot_esq(unit):
    return Q_ESQ * unit


# Totais iniciais (alvenaria 120 + esquadria no preço antigo)
CD_ANTES = BASE_SEM_ALV_ESQ + tot_alv(ALV_ANTES) + tot_esq(UNIT_ESQ_ANTES)

html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Demo · três cenários</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:100%;min-height:100vh}}
body{{font-family:"Segoe UI",Arial,sans-serif;background:#eef1f4;color:#1d2733;font-size:14px}}
.ic{{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}}
.demo-bar{{background:#fff;border-bottom:1px solid #d8dee5;padding:12px 18px 14px}}
.demo-bar h2{{font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:#66727f;margin-bottom:8px}}
.cenarios{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}}
.cen{{text-align:left;background:#f8fafb;border:1px solid #d8dee5;border-radius:10px;padding:10px 12px;cursor:pointer;transition:border-color .15s,box-shadow .15s}}
.cen:hover{{border-color:#17594a}}
.cen.on{{border:2px solid #17594a;background:#f0f8f3;box-shadow:0 2px 8px rgba(23,89,74,.12)}}
.cen .tag{{font-size:10.5px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:#66727f}}
.cen.on .tag{{color:#17594a}}
.cen b{{display:block;font-size:14px;margin:3px 0 4px;line-height:1.25}}
.cen small{{font-size:12px;color:#4f5b67;line-height:1.35}}
.legenda{{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:10px;font-size:13px;color:#33404c}}
.legenda .chip{{background:#e3f3ea;color:#17594a;font-weight:700;font-size:11.5px;padding:3px 9px;border-radius:10px}}
.legenda .acoes{{margin-left:auto;display:flex;gap:8px}}
.btn{{border:1px solid #d8dee5;background:#fff;border-radius:8px;padding:7px 12px;font-size:13px;font-weight:600;color:#33404c;cursor:pointer;display:inline-flex;align-items:center;gap:5px}}
.btn.pri{{background:#17594a;border-color:#17594a;color:#fff}}
.btn:disabled{{opacity:.45;cursor:default}}
input.edit{{width:88px;border:2px solid #17594a;border-radius:6px;padding:4px 6px;font:inherit;font-weight:700;font-variant-numeric:tabular-nums;text-align:right;background:#fff;color:#1d2733}}
input.edit:focus{{outline:2px solid #7cc59f;outline-offset:1px}}
input.edit.sm{{width:64px}}
.edit-wrap{{display:inline-flex;align-items:center;gap:4px;justify-content:flex-end}}
.edit-wrap .velho{{font-size:12px}}
.ico-btn{{width:22px;height:22px;border:0;background:transparent;border-radius:5px;display:grid;place-items:center;color:#66727f;cursor:pointer;padding:0;flex:none}}
.ico-btn .ic{{width:13px;height:13px}}
.ico-btn:hover{{background:#e3f3ea;color:#17594a}}
.ico-btn.conf{{color:#17594a}}
.edit-wrap .edit-btn{{opacity:0;pointer-events:none;transition:opacity .12s}}
.edit-wrap.can-edit:hover .edit-btn,
.edit-wrap.can-edit:focus-within .edit-btn{{opacity:1;pointer-events:auto}}
.edit-wrap.editing .edit-btn{{display:none}}
.edit-wrap .conf-btn{{display:none}}
.edit-wrap.editing .conf-btn{{display:grid}}
.hint{{font-size:11.5px;color:#17594a;font-weight:600;margin-top:6px;padding:8px 9px;background:#f0f8f3;border:1px solid #c5e0d2;border-radius:8px;max-width:280px}}
.hint-top{{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px}}
.hint-top .lbl{{font-size:11px;text-transform:uppercase;letter-spacing:.04em;color:#17594a}}
.hint-row{{display:flex;align-items:center;gap:6px}}
.hint-row .edit{{flex:1;width:auto;text-align:left}}
.tip{{position:relative;flex:none}}
.tip-btn{{width:20px;height:20px;border:1px solid #9bcbb0;background:#fff;border-radius:50%;display:grid;place-items:center;color:#17594a;cursor:help;padding:0}}
.tip-btn .ic{{width:12px;height:12px}}
.tip-box{{display:none;position:absolute;right:0;bottom:calc(100% + 8px);z-index:30;width:272px;padding:11px 12px;background:#1d2733;color:#f4f7fa;border-radius:8px;font-size:12px;font-weight:500;line-height:1.35;box-shadow:0 8px 20px rgba(0,0,0,.18);pointer-events:auto}}
.tip-box::before{{content:"";position:absolute;right:8px;bottom:-5px;border:5px solid transparent;border-top-color:#1d2733}}
.tip.open .tip-box{{display:block}}
.tip-box h4{{font-size:12px;font-weight:700;color:#fff;margin:0 0 8px}}
.tip-box label{{display:flex;flex-direction:column;gap:3px;font-size:10px;text-transform:uppercase;letter-spacing:.03em;color:#9aa8b5;font-weight:600;margin-bottom:8px}}
.tip-box select{{width:100%;border:1px solid #3a4654;background:#2a3441;color:#fff;border-radius:5px;padding:6px 7px;font:inherit;font-weight:600}}
.tip-box select:focus{{outline:1px solid #7cc59f;border-color:#7cc59f}}
.tip-box .tip-nota{{font-size:11px;color:#9aa8b5;font-weight:400;margin:0 0 8px}}
.tip-box .tip-res{{display:grid;gap:4px;padding-top:8px;border-top:1px solid #3a4654;font-size:12px;color:#c5d0db;font-weight:400}}
.tip-box .tip-res div{{display:flex;justify-content:space-between;gap:8px}}
.tip-box .tip-res b{{color:#fff;font-weight:700;font-variant-numeric:tabular-nums}}
.tip-box .tip-usar{{margin-top:8px;width:100%;border:0;border-radius:6px;padding:6px 8px;background:#17594a;color:#fff;font:inherit;font-size:12px;font-weight:700;cursor:pointer}}
.tip-box .tip-usar:hover{{background:#1e6b58}}
.tip-box .tip-usar:disabled{{opacity:.45;cursor:default}}
.fator-ok{{display:none;align-items:center;gap:6px;font-size:12px;color:#17594a;font-weight:700}}
.hint.done .hint-row{{display:none}}
.hint.done .fator-ok{{display:inline-flex}}
.pulse-alvo{{animation:pulseAlvo .9s ease 2}}
@keyframes pulseAlvo{{0%,100%{{background:transparent}}50%{{background:#d8f0e4}}}}
td.pulse-alvo,td.pulse-alvo .q,td.pulse-alvo .conv{{border-radius:4px}}
.campo-ativo td{{background:#f0f8f3}}
header{{display:flex;align-items:center;gap:14px;background:#fff;border-bottom:1px solid #d8dee5;padding:0 18px;height:50px}}
.marca{{display:flex;align-items:center;gap:7px;font-weight:700;font-size:15px;color:#17594a}}
.marca .ic{{width:22px;height:22px}}
.obra{{display:flex;align-items:center;gap:6px;border:1px solid #d8dee5;border-radius:6px;padding:4px 9px;font-weight:600}}
.obra small{{color:#66727f;font-weight:400}}
nav.mod{{display:flex;gap:2px;margin-left:10px;height:100%}}
nav.mod a{{display:flex;align-items:center;padding:0 11px;color:#4f5b67;border-bottom:2px solid transparent;cursor:pointer;text-decoration:none}}
nav.mod a.at{{color:#17594a;font-weight:600;border-color:#17594a}}
.dir{{margin-left:auto;display:flex;align-items:center;gap:6px}}
.bt{{width:28px;height:28px;border:1px solid #d8dee5;border-radius:6px;display:grid;place-items:center;color:#4f5b67;background:#fff}}
.av{{width:28px;height:28px;border-radius:50%;background:#17594a;color:#fff;display:grid;place-items:center;font-size:11px;font-weight:700}}
.corpo{{display:flex;min-height:calc(100vh - 50px - 140px)}}
aside{{width:206px;flex:none;background:#fff;border-right:1px solid #d8dee5;padding:12px 8px}}
aside h3{{font-size:11.5px;text-transform:uppercase;letter-spacing:.05em;color:#66727f;display:flex;align-items:center;padding:0 6px 8px}}
.no{{display:flex;align-items:center;gap:6px;padding:4px 6px;border-radius:5px;font-size:13.5px;color:#33404c}}
.no .ic{{width:15px;height:15px;color:#66727f}} .no .mini-ic{{width:12px;height:12px}}
.raiz{{font-weight:700}} .pav{{font-weight:600;padding-left:8px}}
.et{{padding-left:44px;position:relative;cursor:pointer}}
.et::before{{content:"";position:absolute;left:33px;top:50%;width:5px;height:5px;border-radius:50%;background:#b8c0c8;transform:translateY(-50%)}}
.et.sel{{background:#e3f3ea;color:#17594a;font-weight:600}} .et.sel::before{{background:#17594a}}
main{{flex:1;padding:14px 16px 16px;min-width:0}}
.tit{{display:flex;align-items:center;gap:10px;margin-bottom:10px}}
.tit h1{{font-size:19px;font-weight:700}}
.chip{{font-size:12px;padding:3px 9px;border-radius:10px;background:#e8edf2;color:#33404c;font-weight:600}}
.painel{{background:#fff;border:1px solid #d8dee5;border-radius:8px;overflow:hidden}}
table{{width:100%;border-collapse:collapse;font-size:13px}}
th{{text-align:left;font-size:11.5px;text-transform:uppercase;letter-spacing:.04em;color:#66727f;font-weight:600;padding:7px 8px;border-bottom:1px solid #d8dee5;background:#f8fafb}}
th.n,td.n{{text-align:right;font-variant-numeric:tabular-nums}} th.c,td.c{{text-align:center}}
td{{padding:7px 8px;border-bottom:1px solid #eef1f4;vertical-align:middle}}
td small{{display:block;font-size:11.5px;color:#66727f;margin-top:1px}}
.b{{font-weight:700}} .m{{color:#66727f}}
.orig{{display:flex;gap:6px;align-items:flex-start}}
.orig b{{font-weight:600;font-size:12.5px}} .orig .elo{{width:15px;height:15px;color:#17594a;margin-top:2px}}
.badge{{font-size:10.5px;font-weight:700;background:#17594a;color:#fff;border-radius:8px;padding:0 6px;margin-left:5px}}
.q{{display:inline-flex;align-items:center;gap:4px}} .cad{{width:12px;height:12px;color:#8a95a1}}
.conv{{font-size:11px!important}}
.tag{{font-size:10.5px;font-weight:700;padding:0 5px;border-radius:3px;margin-right:4px}}
.tag.sin{{background:#e3ecf7;color:#2b5797}} .tag.cot{{background:#fbefd9;color:#9a5b00}}
tr.dest td{{background:#f0f8f3}} tr.dest td:first-child{{box-shadow:inset 3px 0 0 #17594a}}
tr.alt td{{background:#fdf8ee}} tr.alt td:first-child{{box-shadow:inset 3px 0 0 #c9861a}}
tr.err td{{background:#fbeceb}} tr.err td:first-child{{box-shadow:inset 3px 0 0 #b3261e}}
.velho{{color:#8a95a1;text-decoration:line-through;margin-right:6px}}
.novo{{color:#9a5b00;font-weight:700}}
.rodape{{display:flex;align-items:stretch;gap:0;border-top:1px solid #d8dee5;background:#f8fafb}}
.rodape div{{padding:9px 16px;border-right:1px solid #e1e6eb}}
.rodape small{{display:block;font-size:11.5px;color:#66727f}}
.rodape b{{font-size:16px;font-variant-numeric:tabular-nums}}
.rodape .final{{margin-left:auto;background:#17594a;color:#fff;border:0}}
.rodape .final small{{color:#cfe6dc}} .rodape .final b{{font-size:19px}}
.nota{{font-size:12px;color:#66727f;display:flex;align-items:center;gap:5px;padding:8px 2px 0}}
.aviso{{display:flex;align-items:center;gap:8px;background:#fdf5e6;border:1px solid #efd4a2;color:#7a4b00;border-radius:8px;padding:8px 12px;font-size:13px;margin-bottom:10px}}
.aviso.erro{{background:#fbeceb;border-color:#e8b4b0;color:#8a1f18}}
.aviso .ic{{width:16px;height:16px}}
.hidden{{display:none!important}}
.aviso.hidden,.painel-view.hidden{{display:none}}
.toast{{position:fixed;bottom:20px;left:50%;transform:translateX(-50%) translateY(20px);background:#1d2733;color:#fff;padding:10px 16px;border-radius:10px;font-size:13.5px;opacity:0;pointer-events:none;transition:opacity .2s,transform .2s;z-index:20;display:flex;align-items:center;gap:8px;max-width:90vw}}
.toast.show{{opacity:.95;transform:translateX(-50%) translateY(0)}}
.toast .ic{{color:#7cc59f}}
.passos{{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}}
.passos span{{font-size:11.5px;background:#e8edf2;color:#4f5b67;border-radius:8px;padding:2px 8px;font-weight:600}}
.passos span.ok{{background:#e3f3ea;color:#17594a}}
.view-estr .cab{{display:flex;align-items:center;gap:8px;padding:9px 10px;border-bottom:1px solid #d8dee5}}
.view-estr .cab h2{{font-size:15px}}
tr.cen-alv.oculto,tr.cen-esq.oculto{{display:none}}
.nota[data-cen]{{display:none}}
.nota[data-cen].on{{display:flex}}
</style>
</head>
<body>
<div class="demo-bar">
  <h2>Demonstração · três cenários do estudo de caso</h2>
  <div class="cenarios">
    <button type="button" class="cen on" data-cenario="esquadria">
      <span class="tag">Cenário 1</span>
      <b>Cotação de esquadria atrasada</b>
      <small>O que testa: troca de preço sem perder o vínculo</small>
    </button>
    <button type="button" class="cen" data-cenario="alvenaria">
      <span class="tag">Cenário 2</span>
      <b>Alvenaria de 120 para 135 m²</b>
      <small>O que testa: propagação da correção (tudo ou nada)</small>
    </button>
    <button type="button" class="cen" data-cenario="milheiro">
      <span class="tag">Cenário 3</span>
      <b>Bloco vendido por milheiro</b>
      <small>O que testa: conversão de unidade / unidade compatível</small>
    </button>
  </div>
  <div class="legenda">
    <span class="chip" id="conceito">vínculo</span>
    <span id="legenda-txt">Aplique a nova cotação: o preço muda e o elo com o item permanece.</span>
    <div class="acoes">
      <button type="button" class="btn" id="btn-desfazer" disabled>{ic("voltar")}Desfazer</button>
      <button type="button" class="btn pri" id="btn-aplicar">{ic("check")}Confirmar novo preço</button>
    </div>
  </div>
  <div class="passos" id="passos" hidden></div>
</div>

<header>
  <div class="marca">{ic("logo")}Estrutural</div>
  <div class="obra">Sobrado Residencial <small>· Cliente: Silva</small>{ic("seta")}</div>
  <nav class="mod">
    <a data-view="estrutura">Estrutura</a>
    <a class="at" data-view="orcamento">Orçamento</a>
    <a>Cronograma</a>
    <a>Indicadores</a>
    <a>Aprovações</a>
    <a>Acessos</a>
  </nav>
  <div class="dir"><div class="bt">{ic("ajuda")}</div><div class="bt">{ic("sino")}</div><div class="av">MS</div></div>
</header>

<div class="corpo">
<aside>
  <h3>Estrutura da obra</h3>
  <div class="no raiz">{ic("pasta")}Sobrado Residencial</div>
  <div class="no pav">{ic("seta","ic mini-ic")}{ic("camada")}Obra geral</div>
  <div class="no et" data-focus="prelim">Serviços preliminares</div>
  <div class="no et">Fundação</div>
  <div class="no pav">{ic("seta","ic mini-ic")}{ic("camada")}Térreo</div>
  <div class="no et">Superestrutura</div>
  <div class="no et sel" data-focus="alvenaria">Alvenaria</div>
  <div class="no et" data-focus="esquadria">Esquadrias</div>
  <div class="no et">Revestimentos</div>
</aside>

<main>
  <!-- ORÇAMENTO -->
  <div class="painel-view" id="view-orcamento">
    <div class="tit"><h1>Orçamento</h1><span class="chip">SINAPI PR · ref. 09/2026</span><span class="chip">BDI 24,50%</span></div>
    <div class="aviso hidden" id="aviso-orc"></div>
    <div class="painel">
      <table>
        <tr>
          <th>Descrição e fonte do preço</th>
          <th>Origem do quantitativo</th>
          <th class="c">Un.</th>
          <th class="n">Quant.</th>
          <th class="n">Unit. (R$)</th>
          <th class="n">Total (R$)</th>
        </tr>
        <tr class="grupo cen-alv"><td colspan="5"><span class="m">Térreo ›</span> <b>Alvenaria</b></td><td class="n b" id="sub-alv">{br(tot_alv(ALV_ANTES))}</td></tr>
        <tr class="cen-alv" id="row-assent">
          <td class="desc">Alvenaria de vedação com blocos cerâmicos 9×19×19 cm
            <small><span class="tag sin">SINAPI</span> 103328 · ref. 09/2026</small></td>
          <td><div class="orig">{ic("elo","ic elo")}<div><b>Alvenaria de vedação</b><span class="badge">2 linhas</span>
            <small>Térreo › Alvenaria</small></div></div></td>
          <td class="c">m²</td>
          <td class="n"><div class="q">{ic("cadeado","ic cad")}<span id="q-assent">{br(ALV_ANTES)}</span></div></td>
          <td class="n">{br(UNIT_ASSENT)}</td>
          <td class="n b" id="t-assent">{br(ALV_ANTES * UNIT_ASSENT)}</td>
        </tr>
        <tr class="cen-alv" id="row-bloco">
          <td class="desc">Bloco cerâmico de vedação 9×19×19 cm (fornecimento)
            <small><span class="tag cot">Cotação</span> Cerâmica Paraná · 12/10/2026</small></td>
          <td><div class="orig">{ic("elo","ic elo")}<div><b>Alvenaria de vedação</b><span class="badge">2 linhas</span>
            <small>Térreo › Alvenaria</small></div></div>
            <div class="hint hidden" id="hint-fator">
              <div class="hint-top">
                <span class="lbl">Fator m² → mil</span>
                <div class="tip" id="tip-fator">
                  <button type="button" class="tip-btn" id="btn-tip-fator" title="Como calcular o fator" aria-label="Como calcular o fator">{ic("ajuda")}</button>
                  <div class="tip-box" role="dialog" aria-label="Calcular fator">
                    <h4>Bloco SINAPI</h4>
                    <p class="tip-nota">Escolha a dimensão da base. Junta 1 cm na face; a espessura não entra no fator.</p>
                    <label>Dimensão
                      <select id="sel-bloco" aria-label="Dimensão do bloco SINAPI">
                        <option value="19x19" data-h="19" data-c="19" selected>9×19×19 cm</option>
                        <option value="19x29" data-h="19" data-c="29">9×19×29 cm</option>
                        <option value="19x39" data-h="19" data-c="39">9×19×39 cm</option>
                        <option value="19x19-14" data-h="19" data-c="19">14×19×19 cm</option>
                        <option value="19x29-14" data-h="19" data-c="29">14×19×29 cm</option>
                        <option value="19x39-14" data-h="19" data-c="39">14×19×39 cm</option>
                      </select>
                    </label>
                    <div class="tip-res">
                      <div><span>Módulo (face+junta)</span><b id="dim-mod">20×20 cm</b></div>
                      <div><span>Blocos / m²</span><b id="dim-un">25,00</b></div>
                      <div><span>Fator mil/m²</span><b id="dim-fat">0,025</b></div>
                    </div>
                    <button type="button" class="tip-usar" id="btn-usar-fator">Usar e fechar</button>
                  </div>
                </div>
              </div>
              <div class="hint-row">
                <input class="edit sm" id="inp-fator" type="text" inputmode="decimal" value="" placeholder="ex.: 0,025" aria-label="Fator de conversão m² para mil">
                <button type="button" class="ico-btn conf-btn conf" id="btn-ok-fator" title="Confirmar fator" aria-label="Confirmar fator" style="display:grid">{ic("check")}</button>
              </div>
              <div class="fator-ok" id="fator-ok">{ic("check")}<span id="fator-ok-txt">Fator aplicado</span></div>
            </div>
          </td>
          <td class="c">mil</td>
          <td class="n" id="cel-q-bloco"><div class="q">{ic("cadeado","ic cad")}<span id="q-bloco">{br(ALV_ANTES * FATOR_MIL)}</span></div>
            <small class="conv hidden" id="conv-bloco">{br(ALV_ANTES)} m² × 0,025</small></td>
          <td class="n">{br(UNIT_BLOCO)}</td>
          <td class="n b" id="t-bloco">{br(ALV_ANTES * FATOR_MIL * UNIT_BLOCO)}</td>
        </tr>
        <tr class="cen-alv" id="row-verga">
          <td class="desc">Verga pré-moldada para portas e janelas
            <small><span class="tag sin">SINAPI</span> 93182 · ref. 09/2026</small></td>
          <td><div class="orig">{ic("elo","ic elo")}<div><b>Vergas e contravergas</b>
            <small>Térreo › Alvenaria</small></div></div></td>
          <td class="c">m</td>
          <td class="n"><div class="q">{ic("cadeado","ic cad")}18,40</div></td>
          <td class="n">52,80</td>
          <td class="n b">971,52</td>
        </tr>
        <tr class="cen-alv hidden" id="row-incomp">
          <td class="desc">Tentativa de vínculo: bloco (mil) ← item em m² sem fator
            <small><span class="tag cot">Cotação</span> rejeitada pelo sistema</small></td>
          <td><div class="orig">{ic("semelo","ic elo")}<div><b>Unidade incompatível</b>
            <small>m² ≠ mil · sem fator declarado</small></div></div></td>
          <td class="c">mil</td>
          <td class="n">—</td>
          <td class="n">—</td>
          <td class="n b">—</td>
        </tr>
        <tr class="grupo cen-esq"><td colspan="5"><span class="m">Térreo ›</span> <b>Esquadrias</b></td><td class="n b" id="sub-esq">{br(tot_esq(UNIT_ESQ_ANTES))}</td></tr>
        <tr class="cen-esq dest" id="row-esq">
          <td class="desc">Janela de alumínio 1,20×1,20 m (fornecimento e instalação)
            <small><span class="tag cot">Cotação</span> Esquadrias Sul · 02/09/2026</small></td>
          <td><div class="orig">{ic("elo","ic elo")}<div><b>Janelas de alumínio</b>
            <small>Térreo › Esquadrias</small></div></div></td>
          <td class="c">un</td>
          <td class="n"><div class="q">{ic("cadeado","ic cad")}{br(Q_ESQ, 0)}</div></td>
          <td class="n"><div class="edit-wrap" id="u-esq-wrap">
            <span class="velho" id="u-esq-velho" hidden>{br(UNIT_ESQ_ANTES)}</span>
            <span id="u-esq-txt">{br(UNIT_ESQ_ANTES)}</span>
            <button type="button" class="ico-btn edit-btn" id="btn-edit-esq" title="Editar preço" aria-label="Editar preço">{ic("lapis")}</button>
            <input class="edit hidden" id="inp-esq" type="text" inputmode="decimal" value="{br(UNIT_ESQ_ANTES)}" aria-label="Preço unitário da esquadria">
            <button type="button" class="ico-btn conf-btn conf" id="btn-ok-esq" title="Confirmar" aria-label="Confirmar preço">{ic("check")}</button>
          </div></td>
          <td class="n b" id="t-esq">{br(tot_esq(UNIT_ESQ_ANTES))}</td>
        </tr>
      </table>
      <div class="rodape">
        <div><small>Custo direto</small><b id="cd">R$ {br(CD_ANTES)}</b></div>
        <div><small>BDI (24,50%)</small><b id="bdi">R$ {br(CD_ANTES * BDI)}</b></div>
        <div class="final"><small>Preço final da obra</small><b id="pf">R$ {br(CD_ANTES * (1 + BDI))}</b></div>
      </div>
    </div>
    <div class="nota on" data-cen="esquadria">{ic("info")}Cenário 1 · só o preço da cotação muda; o vínculo com o item permanece.</div>
    <div class="nota" data-cen="alvenaria">{ic("info")}Cenário 2 · a correção do item propaga para as linhas vinculadas na mesma transação.</div>
    <div class="nota" data-cen="milheiro">{ic("info")}Cenário 3 · o fator converte m² em mil; o resultado aparece na coluna Quant. da linha do bloco.</div>
  </div>

  <!-- ESTRUTURA -->
  <div class="painel-view view-estr hidden" id="view-estrutura">
    <div class="tit"><h1>Estrutura da obra</h1><span class="chip">itens quantitativos</span></div>
    <div class="aviso hidden" id="aviso-est"></div>
    <div class="painel">
      <div class="cab"><span class="m">Térreo ›</span><h2 id="est-titulo">Alvenaria</h2><span class="chip" id="est-chip">3 itens</span></div>
      <table>
        <tr>
          <th>Item quantitativo</th>
          <th>Disciplina de origem</th>
          <th class="c">Un.</th>
          <th class="n">Quantidade</th>
          <th>No orçamento</th>
        </tr>
        <tr id="est-alv" class="alt">
          <td class="b">Alvenaria de vedação</td>
          <td><span class="tag sin">Estrutural</span><small class="m">Eberick · 02/09/2026</small></td>
          <td class="c">m²</td>
          <td class="n" id="est-q-alv"><div class="edit-wrap" id="est-q-wrap">
            <span class="velho" id="est-velho" hidden>{br(ALV_ANTES)}</span>
            <b id="est-q-val">{br(ALV_ANTES)}</b>
            <button type="button" class="ico-btn edit-btn" id="btn-edit-alv" title="Editar quantidade" aria-label="Editar quantidade">{ic("lapis")}</button>
            <input class="edit hidden" id="inp-alv" type="text" inputmode="decimal" value="{br(ALV_ANTES)}" aria-label="Quantidade de alvenaria">
            <button type="button" class="ico-btn conf-btn conf" id="btn-ok-alv" title="Confirmar" aria-label="Confirmar quantidade">{ic("check")}</button>
          </div></td>
          <td><span class="orig" style="color:#17594a;font-weight:600;display:inline-flex;gap:5px;align-items:center">{ic("elo","ic elo")}2 linhas</span></td>
        </tr>
        <tr>
          <td class="b">Vergas e contravergas</td>
          <td><span class="tag sin">Estrutural</span><small class="m">Eberick · 02/09/2026</small></td>
          <td class="c">m</td>
          <td class="n">18,40</td>
          <td><span style="color:#17594a;font-weight:600;display:inline-flex;gap:5px;align-items:center">{ic("elo","ic elo")}1 linha</span></td>
        </tr>
        <tr id="est-esq">
          <td class="b">Janelas de alumínio</td>
          <td><span class="tag cot">Arquitetônico</span><small class="m">Planilha · 14/10/2026</small></td>
          <td class="c">un</td>
          <td class="n">{br(Q_ESQ, 0)}</td>
          <td><span style="color:#17594a;font-weight:600;display:inline-flex;gap:5px;align-items:center">{ic("elo","ic elo")}1 linha</span></td>
        </tr>
      </table>
    </div>
    <div class="nota">{ic("info")}Os itens são a fonte das quantidades do orçamento. Ao confirmar, as linhas vinculadas recalculam juntas.</div>
  </div>
</main>
</div>

<div class="toast" id="toast">{ic("check")}<span id="toast-txt"></span></div>

<script>
(function(){{
  const BDI = {BDI};
  const FATOR = {FATOR_MIL};
  const ALV0 = {ALV_ANTES};
  const U_ASS = {UNIT_ASSENT}, U_BLO = {UNIT_BLOCO};
  const U_ESQ0 = {UNIT_ESQ_ANTES};
  const Q_ESQ = {Q_ESQ};
  const BASE = {BASE_SEM_ALV_ESQ};
  const VERGA = 18.40 * 52.80;

  const S = {{
    esquadria: {{
      conceito: 'vínculo',
      antes: 'Passe o mouse no preço, clique no lápis, altere e confirme. O elo com o item permanece.',
      depois: 'Preço atualizado por você. O vínculo com “Janelas de alumínio” permanece intacto.',
      view: 'orcamento',
      focus: 'esquadria',
      btn: 'Confirmar novo preço',
    }},
    alvenaria: {{
      conceito: 'propagação',
      antes: 'Passe o mouse na quantidade, clique no lápis, altere (ex.: 135) e confirme.',
      depois: 'Transação concluída. Orçamento e estrutura contam a mesma história.',
      view: 'estrutura',
      focus: 'alvenaria',
      btn: 'Confirmar e propagar',
    }},
    milheiro: {{
      conceito: 'conversão',
      antes: 'Abra o ? · escolha a dimensão SINAPI do bloco · use o fator · confirme. Vazio rejeita.',
      depois: 'Olhe a coluna Quant. do bloco: m² × fator = mil. O total e o preço final acompanham.',
      view: 'orcamento',
      focus: 'alvenaria',
      btn: 'Confirmar fator',
    }},
  }};

  let cenario = 'esquadria';
  let aplicado = false;
  let qAlv = ALV0;
  let uEsq = U_ESQ0;
  let fator = FATOR;

  const $ = (id) => document.getElementById(id);
  const fmt = (v, c=2) => v.toLocaleString('pt-BR', {{minimumFractionDigits:c, maximumFractionDigits:c}});
  function parseBR(s){{
    if (s == null) return NaN;
    const t = String(s).trim().replace(/\\s/g,'').replace(/\\./g,'').replace(',', '.');
    return Number(t);
  }}

  function totAlv(q, f){{ return q*U_ASS + q*(f||0)*U_BLO + VERGA; }}
  function totEsq(u){{ return Q_ESQ * u; }}
  function custoDireto(q, u, f){{ return BASE + totAlv(q, f) + totEsq(u); }}

  function pintarTotais(){{
    const cd = custoDireto(qAlv, uEsq, fator);
    $('cd').textContent = 'R$ ' + fmt(cd);
    $('bdi').textContent = 'R$ ' + fmt(cd * BDI);
    $('pf').textContent = 'R$ ' + fmt(cd * (1+BDI));
  }}

  function pintarAlv(destacar){{
    const mil = qAlv * fator;
    const milOk = Number.isFinite(fator) && fator > 0;
    $('q-assent').textContent = fmt(qAlv);
    $('q-bloco').textContent = milOk ? fmt(mil) : '—';
    $('conv-bloco').textContent = milOk ? (fmt(qAlv) + ' m² × ' + fmt(fator, 3)) : '';
    $('conv-bloco').classList.toggle('hidden', !(cenario === 'milheiro' && milOk && aplicado));
    $('t-assent').textContent = fmt(qAlv * U_ASS);
    $('t-bloco').textContent = milOk ? fmt(mil * U_BLO) : '—';
    $('sub-alv').textContent = fmt(totAlv(qAlv, milOk ? fator : FATOR));
    $('est-q-val').textContent = fmt(qAlv);
    $('est-velho').hidden = !destacar;
    $('est-q-val').className = destacar ? 'novo' : '';
    if ($('inp-alv').classList.contains('hidden')) $('est-q-val').hidden = false;
    $('est-alv').classList.toggle('alt', destacar);
    $('row-assent').classList.toggle('alt', destacar && cenario !== 'esquadria');
    $('row-bloco').classList.toggle('alt', destacar && cenario === 'milheiro');
    $('row-assent').classList.toggle('dest', cenario === 'alvenaria' || cenario === 'milheiro');
    $('row-bloco').classList.toggle('dest', cenario === 'milheiro');
  }}

  function pintarEsq(destacar){{
    $('u-esq-txt').textContent = fmt(uEsq);
    if ($('inp-esq').classList.contains('hidden')) $('u-esq-txt').hidden = false;
    $('u-esq-velho').hidden = !destacar;
    $('t-esq').textContent = fmt(totEsq(uEsq));
    $('sub-esq').textContent = fmt(totEsq(uEsq));
    $('row-esq').classList.toggle('alt', destacar);
    $('row-esq').classList.toggle('dest', cenario === 'esquadria');
  }}

  function focarCenario(){{
    document.querySelectorAll('tr.cen-alv').forEach(tr => {{
      tr.classList.toggle('oculto', cenario === 'esquadria');
    }});
    document.querySelectorAll('tr.cen-esq').forEach(tr => {{
      tr.classList.toggle('oculto', cenario === 'milheiro');
    }});
    document.querySelectorAll('.nota[data-cen]').forEach(n => {{
      n.classList.toggle('on', n.dataset.cen === cenario);
    }});
    const wrapE = $('u-esq-wrap');
    const wrapA = $('est-q-wrap');
    wrapE.classList.toggle('can-edit', cenario === 'esquadria' && !aplicado);
    wrapA.classList.toggle('can-edit', cenario === 'alvenaria' && !aplicado);
    if (cenario !== 'esquadria') wrapE.classList.remove('editing');
    if (cenario !== 'alvenaria') wrapA.classList.remove('editing');
  }}

  function toast(msg){{
    $('toast-txt').textContent = msg;
    const t = $('toast');
    t.classList.add('show');
    clearTimeout(toast._tm);
    toast._tm = setTimeout(() => t.classList.remove('show'), 3200);
  }}

  function passosAlv(on){{
    const el = $('passos');
    if (!on) {{ el.hidden = true; return; }}
    el.hidden = false;
    el.innerHTML = '<span class="ok">1. Atualiza o item</span><span class="ok">2. Recalcula linhas</span><span class="ok">3. Custo, BDI e preço</span><span class="ok">4. Indicadores</span>';
  }}

  function esconderEdicao(){{
    $('inp-esq').classList.add('hidden');
    $('u-esq-txt').hidden = false;
    $('u-esq-wrap').classList.remove('editing');
    $('inp-alv').classList.add('hidden');
    $('est-q-val').hidden = false;
    $('est-q-wrap').classList.remove('editing');
    if (cenario !== 'milheiro') $('hint-fator').classList.add('hidden');
    $('row-esq').classList.remove('campo-ativo');
    $('est-alv').classList.remove('campo-ativo');
    if (cenario !== 'milheiro' || !aplicado) $('row-bloco').classList.remove('campo-ativo');
    $('tip-fator').classList.remove('open');
  }}

  function destacarQuantBloco(){{
    const cel = $('cel-q-bloco');
    cel.classList.remove('pulse-alvo');
    void cel.offsetWidth;
    cel.classList.add('pulse-alvo');
  }}

  function campoEmEdicao(){{
    if (cenario === 'esquadria') return $('u-esq-wrap').classList.contains('editing');
    if (cenario === 'alvenaria') return $('est-q-wrap').classList.contains('editing');
    return !$('hint-fator').classList.contains('hidden');
  }}

  function abrirEdicao(){{
    if (aplicado) return;
    if (cenario === 'esquadria') {{
      $('u-esq-txt').hidden = true;
      $('inp-esq').classList.remove('hidden');
      $('inp-esq').value = fmt(uEsq);
      $('u-esq-wrap').classList.add('editing');
      $('row-esq').classList.add('campo-ativo');
      setTimeout(() => {{ $('inp-esq').focus(); $('inp-esq').select(); }}, 30);
    }} else if (cenario === 'alvenaria') {{
      $('est-q-val').hidden = true;
      $('inp-alv').classList.remove('hidden');
      $('inp-alv').value = fmt(qAlv);
      $('est-q-wrap').classList.add('editing');
      $('est-alv').classList.add('campo-ativo');
      setTimeout(() => {{ $('inp-alv').focus(); $('inp-alv').select(); }}, 30);
    }}
  }}

  function prepararEdicao(){{
    esconderEdicao();
    focarCenario();
    if (cenario === 'esquadria') {{
      $('row-esq').classList.add('campo-ativo');
    }} else if (cenario === 'alvenaria') {{
      $('est-alv').classList.add('campo-ativo');
    }} else {{
      const hf = $('hint-fator');
      hf.classList.remove('hidden', 'done');
      $('inp-fator').value = '';
      $('fator-ok-txt').textContent = 'Fator aplicado';
      $('row-bloco').classList.remove('hidden');
      $('row-bloco').classList.add('campo-ativo');
      $('conv-bloco').classList.add('hidden');
      $('cel-q-bloco').classList.remove('pulse-alvo');
      setTimeout(() => $('inp-fator').focus(), 40);
    }}
  }}

  function resetVisual(){{
    qAlv = ALV0; uEsq = U_ESQ0;
    fator = cenario === 'milheiro' ? 0 : FATOR;
    focarCenario();
    pintarAlv(false);
    pintarEsq(false);
    pintarTotais();
    $('row-incomp').classList.add('hidden');
    $('row-incomp').classList.remove('err');
    $('row-bloco').classList.remove('err');
    if (cenario !== 'esquadria') $('row-bloco').classList.remove('hidden');
    $('aviso-orc').classList.add('hidden');
    $('aviso-est').classList.add('hidden');
    passosAlv(false);
    $('inp-fator').value = '';
    $('hint-fator').classList.remove('done');
    $('conv-bloco').classList.add('hidden');
    $('cel-q-bloco').classList.remove('pulse-alvo');
    $('tip-fator').classList.remove('open');
  }}

  function aplicar(){{
    if ((cenario === 'esquadria' || cenario === 'alvenaria') && !campoEmEdicao()) {{
      toast('Clique no lápis ao lado do valor para editar');
      return;
    }}
    if (cenario === 'esquadria') {{
      const v = parseBR($('inp-esq').value);
      if (!Number.isFinite(v) || v <= 0) {{ toast('Informe um preço unitário válido'); $('inp-esq').focus(); return; }}
      uEsq = v;
      esconderEdicao();
      pintarEsq(v !== U_ESQ0);
      pintarTotais();
      toast('Cotação atualizada · vínculo com o item preservado');
      $('aviso-orc').className = 'aviso';
      $('aviso-orc').innerHTML = '{ic("check")}Cotação alterada para R$ ' + fmt(v) + ' · elo com o item intacto';
    }} else if (cenario === 'alvenaria') {{
      const v = parseBR($('inp-alv').value);
      if (!Number.isFinite(v) || v <= 0) {{ toast('Informe uma quantidade válida'); $('inp-alv').focus(); return; }}
      qAlv = v;
      esconderEdicao();
      pintarAlv(v !== ALV0);
      pintarEsq(false);
      pintarTotais();
      passosAlv(true);
      toast('Transação concluída: item → linhas → custo/BDI/preço');
      $('aviso-est').className = 'aviso';
      $('aviso-est').innerHTML = '{ic("check")}<span><b>Correção confirmada</b> · ' + fmt(ALV0) + ' → ' + fmt(v) + ' m² · linhas vinculadas recalculadas</span>';
      $('aviso-orc').className = 'aviso';
      $('aviso-orc').innerHTML = '{ic("check")}Propagação concluída sem erros · visões do engenheiro atualizadas';
    }} else {{
      const raw = $('inp-fator').value.trim();
      const v = raw === '' ? NaN : parseBR(raw);
      if (!Number.isFinite(v) || v <= 0) {{
        $('row-incomp').classList.remove('hidden');
        $('row-incomp').classList.add('err');
        $('aviso-orc').className = 'aviso erro';
        $('aviso-orc').innerHTML = '{ic("alerta")}<span><b>Unidade incompatível</b> · m² ≠ mil sem fator · vínculo rejeitado. Use o ? para calcular o fator.</span>';
        toast('Vínculo rejeitado · informe o fator de conversão');
        $('btn-aplicar').innerHTML = '{ic("check")}Confirmar fator';
        $('legenda-txt').textContent = 'Sem fator, o sistema rejeita. Abra o ? e digite 0,025.';
        $('inp-fator').focus();
        $('btn-desfazer').disabled = false;
        return;
      }}
      fator = v;
      $('row-incomp').classList.add('hidden');
      $('row-bloco').classList.remove('hidden');
      aplicado = true;
      $('hint-fator').classList.add('done');
      $('fator-ok-txt').textContent = 'Fator ' + fmt(fator, 3) + ' · veja Quant. →';
      $('tip-fator').classList.remove('open');
      pintarAlv(true);
      pintarTotais();
      $('conv-bloco').classList.remove('hidden');
      destacarQuantBloco();
      $('aviso-orc').className = 'aviso';
      $('aviso-orc').innerHTML = '{ic("check")}<span><b>Quant. recalculada</b> · ' + fmt(qAlv) + ' m² × ' + fmt(fator, 3) + ' = <b>' + fmt(qAlv*fator) + ' mil</b> na coluna Quantidade</span>';
      toast('Olhe a coluna Quant. do bloco · total e preço final atualizados');
    }}
    aplicado = true;
    $('btn-aplicar').disabled = true;
    $('btn-desfazer').disabled = false;
    $('legenda-txt').textContent = S[cenario].depois;
    focarCenario();
  }}

  function desfazer(){{
    aplicado = false;
    resetVisual();
    prepararEdicao();
    $('btn-aplicar').disabled = false;
    $('btn-aplicar').innerHTML = '{ic("check")}' + S[cenario].btn;
    $('btn-desfazer').disabled = true;
    $('legenda-txt').textContent = S[cenario].antes;
    toast(cenario === 'alvenaria' ? 'Desfaz: sem efeito · estado anterior restaurado' : 'Estado anterior restaurado');
  }}

  function selecionar(nome){{
    cenario = nome;
    aplicado = false;
    document.querySelectorAll('.cen').forEach(c => c.classList.toggle('on', c.dataset.cenario === nome));
    const meta = S[nome];
    $('conceito').textContent = meta.conceito;
    $('legenda-txt').textContent = meta.antes;
    $('btn-aplicar').disabled = false;
    $('btn-aplicar').innerHTML = '{ic("check")}' + meta.btn;
    $('btn-desfazer').disabled = true;
    resetVisual();
    prepararEdicao();
    focarCenario();
    mostrarView(meta.view);
    document.querySelectorAll('.et').forEach(e => e.classList.toggle('sel', e.dataset.focus === meta.focus));
  }}

  function mostrarView(nome){{
    $('view-orcamento').classList.toggle('hidden', nome !== 'orcamento');
    $('view-estrutura').classList.toggle('hidden', nome !== 'estrutura');
    document.querySelectorAll('nav.mod a[data-view]').forEach(a => a.classList.toggle('at', a.dataset.view === nome));
    if (nome === 'estrutura') $('est-titulo').textContent = cenario === 'esquadria' ? 'Esquadrias' : 'Alvenaria';
  }}

  document.querySelectorAll('.cen').forEach(c => c.addEventListener('click', () => selecionar(c.dataset.cenario)));
  document.querySelectorAll('nav.mod a[data-view]').forEach(a => a.addEventListener('click', e => {{
    e.preventDefault();
    mostrarView(a.dataset.view);
  }}));
  $('btn-aplicar').addEventListener('click', aplicar);
  $('btn-desfazer').addEventListener('click', desfazer);
  $('btn-edit-esq').addEventListener('click', e => {{ e.stopPropagation(); if (cenario === 'esquadria') abrirEdicao(); }});
  $('btn-edit-alv').addEventListener('click', e => {{ e.stopPropagation(); if (cenario === 'alvenaria') abrirEdicao(); }});
  $('btn-ok-esq').addEventListener('click', e => {{ e.stopPropagation(); aplicar(); }});
  $('btn-ok-alv').addEventListener('click', e => {{ e.stopPropagation(); aplicar(); }});
  $('btn-ok-fator').addEventListener('click', e => {{ e.stopPropagation(); aplicar(); }});
  const JUNTA_CM = 1;

  function fmtFat(v){{
    return v.toLocaleString('pt-BR', {{minimumFractionDigits: 3, maximumFractionDigits: 4}});
  }}

  function calcFatorDim(){{
    const opt = $('sel-bloco').selectedOptions[0];
    const btn = $('btn-usar-fator');
    if (!opt) {{
      $('dim-mod').textContent = '—';
      $('dim-un').textContent = '—';
      $('dim-fat').textContent = '—';
      btn.disabled = true;
      return null;
    }}
    const h = Number(opt.dataset.h);
    const c = Number(opt.dataset.c);
    const mh = h + JUNTA_CM, mc = c + JUNTA_CM;
    const area = (mh / 100) * (mc / 100);
    const un = area > 0 ? 1 / area : NaN;
    const fat = un / 1000;
    const fatTxt = Number.isFinite(fat) ? fmtFat(fat) : '—';
    $('dim-mod').textContent = mh + '×' + mc + ' cm';
    $('dim-un').textContent = Number.isFinite(un) ? fmt(un) : '—';
    $('dim-fat').textContent = fatTxt;
    btn.disabled = !Number.isFinite(fat) || fat <= 0;
    return Number.isFinite(fat) && fat > 0 ? {{ fat, fatTxt }} : null;
  }}

  function aplicarFatorSelecionado(fechar){{
    const r = calcFatorDim();
    if (r == null) return;
    const nome = $('sel-bloco').selectedOptions[0].textContent.trim();
    $('inp-fator').value = r.fatTxt;
    if (fechar) {{
      $('tip-fator').classList.remove('open');
      $('inp-fator').focus();
      toast(nome + ' → fator ' + r.fatTxt + ' · confirme para recalcular Quant.');
    }}
  }}

  $('tip-fator').addEventListener('click', e => e.stopPropagation());
  $('btn-tip-fator').addEventListener('click', e => {{
    e.preventDefault();
    e.stopPropagation();
    const tip = $('tip-fator');
    tip.classList.toggle('open');
    if (tip.classList.contains('open')) calcFatorDim();
  }});
  document.addEventListener('click', () => $('tip-fator').classList.remove('open'));
  $('sel-bloco').addEventListener('change', () => aplicarFatorSelecionado(false));
  $('btn-usar-fator').addEventListener('click', e => {{
    e.stopPropagation();
    aplicarFatorSelecionado(true);
  }});
  ['inp-esq','inp-alv','inp-fator'].forEach(id => {{
    $(id).addEventListener('keydown', e => {{ if (e.key === 'Enter') {{ e.preventDefault(); aplicar(); }} }});
  }});

  selecionar('esquadria');
}})();
</script>
</body>
</html>
'''

Path(__file__).with_name("demo-cenarios.html").write_text(html, encoding="utf-8")
print("ok", Path(__file__).with_name("demo-cenarios.html"))
