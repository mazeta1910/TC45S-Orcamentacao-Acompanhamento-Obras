"""Gera o HTML do protótipo de apontamento de avanço (visão do canteiro, celular)."""
from pathlib import Path


def br(v, casas=2):
    return f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


ICON = {
    "logo": '<path d="M3 21h18M5 21V8l7-5 7 5v13M9 21v-6h6v6"/>',
    "voltar": '<path d="M15 6l-6 6 6 6"/>',
    "dir": '<path d="M10 7l5 5-5 5"/>',
    "seta": '<path d="M7 10l5 5 5-5"/>',
    "lista": '<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/>',
    "relogio": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "mais": '<path d="M12 5v14M5 12h14"/>',
    "menos": '<path d="M5 12h14"/>',
    "check": '<path d="M5 12l5 5 9-10"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    "ok": '<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>',
    "camada": '<path d="M12 3l9 5-9 5-9-5zM3 13l9 5 9-5"/>',
    "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
    "foto": '<rect x="4" y="5" width="16" height="14" rx="2"/><circle cx="9" cy="10" r="1.5"/><path d="M20 16l-5-5-8 8"/>',
    "lapis": '<path d="M4 20h4L19 9l-4-4L4 16zM13 7l4 4"/>',
    "x": '<path d="M7 7l10 10M17 7L7 17"/>',
    "alerta": '<circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.5h.01"/>',
}


def ic(nome, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24">{ICON[nome]}</svg>'


def status_bar():
    return ('<div class="sb"><b>9:41</b><span class="sbi"><i></i><i></i><i></i>'
            '<em></em></span></div>')


def nav(ativo):
    out = ""
    for nome, rot, badge, alvo in (
        ("lista", "Etapas", 0, "a"),
        ("relogio", "Meus registros", 1, "c"),
        ("user", "Perfil", 0, ""),
    ):
        on = rot == ativo
        b = f'<em class="bdg">{badge}</em>' if badge else ""
        data = f' data-ir="{alvo}"' if alvo else ""
        out += (f'<span class="ni{" on" if on else ""}" role="button"{data}>{ic(nome)}{b}</span>'
                f'<span{" class=at" if on else ""}{data}>{rot}</span>')
    return f"<nav>{out}</nav>"


# Tela 1: etapas da obra
GRUPOS = [
    ("Obra geral", [("Instalações elétricas", 36, "28/10", False),
                    ("Instalações hidrossanitárias", 44, "30/10 · 1 rejeitado", False)]),
    ("Térreo", [("Alvenaria", 51, "28/10", True), ("Revestimentos", 0, None, False)]),
    ("1º pavimento", [("Superestrutura", 94, "29/10", False), ("Alvenaria", 22, "30/10", False)]),
    ("Cobertura", [("Cobertura", 0, None, False)]),
]
lista = ""
for pav, etapas in GRUPOS:
    lista += f'<div class="gp">{ic("camada")}{pav}</div>'
    for nome, pct, ult, sel in etapas:
        u = f"último registro {ult}" if ult else "sem registros"
        u = u.replace("· 1 rejeitado", '· <span class="rej">1 rejeitado</span>')
        ir = ' data-ir="b"' if sel else ""
        lista += f'''<div class="et{' sel' if sel else ''}" role="button"{ir}><div class="et-t"><b>{nome}</b><span class="pct">{pct}%</span>{ic("dir","ic chev")}</div>
<div class="bar"><i style="width:{pct}%"></i></div><small>{u}</small></div>'''
lista += f'<div class="concl">{ic("ok")}3 etapas concluídas{ic("seta","ic chev")}</div>'

tela1 = f'''<div class="fone" data-tela="a">{status_bar()}
<div class="top"><div class="marca">{ic("logo")}</div><div><b>Sobrado Residencial</b><small>Olá, Carlos · mestre de obras</small></div><div class="av">CS</div></div>
<div class="cont"><h2>Etapas da obra</h2><p class="sub">Toque na etapa para registrar o que foi executado.</p>{lista}</div>
{nav("Etapas")}</div>'''

# Tela 2: apontamento do item
TOTAL, ANT, HOJE = 120.0, 61.2, 42.0
NOVO = ANT + HOJE
p_ant, p_novo = ANT / TOTAL * 100, NOVO / TOTAL * 100
tela2 = f'''<div class="fone" data-tela="b">{status_bar()}
<div class="top"><span class="vt" role="button" data-ir="a">{ic("voltar","ic vt")}</span><div><b>Alvenaria</b><small>Térreo · Sobrado Residencial</small></div></div>
<div class="cont">
  <div class="rot">Item</div>
  <div class="itens"><div class="it sel" role="button" data-item="0"><b>Alvenaria de vedação</b><small>120,00 m²</small></div>
    <div class="it" role="button" data-item="1"><b>Vergas e contravergas</b><small>18,40 m</small></div></div>
  <div class="acum"><span>Acumulado até hoje</span><b><span id="acum-val">{br(ANT)}</span> <span id="acum-un">m²</span> <small>de <span id="total-val">{br(TOTAL)}</span> <span id="total-un">m²</span></small></b></div>
  <div class="rot">Quantidade executada hoje</div>
  <div class="qtd"><span class="stp" role="button" data-delta="-1">{ic("menos")}</span><div class="val"><b id="qtd-val">{br(HOJE)}</b><small id="qtd-un">m²</small></div><span class="stp" role="button" data-delta="1">{ic("mais")}</span></div>
  <div class="rapidos"><span role="button" data-add="1">+1</span><span role="button" data-add="5">+5</span><span class="on" role="button" data-add="10">+10</span><span role="button" data-add="20">+20</span></div>
  <div class="lim">{ic("info")}Máximo para este item: <span id="max-val">{br(TOTAL-ANT)}</span> <span id="max-un">m²</span> (restante)</div>
  <div class="data">{ic("cal")}31/10/2026 · hoje<span class="alt">alterar</span></div>
  <div class="foto"><span class="th"><i class="x">{ic("x")}</i></span><span class="th add">{ic("camera")}</span>
    <div class="ft"><b>Foto do serviço</b><small>opcional · ajuda o engenheiro a conferir</small></div></div>
  <div class="res"><div class="res-t"><span>Novo acumulado</span><b><span id="novo-val">{br(NOVO)}</span> <span id="novo-un">m²</span> · <span id="novo-pct">{p_novo:.0f}</span>%</b></div>
    <div class="bar g"><i class="ant" id="bar-ant" style="width:{p_ant:.1f}%"></i><i class="hoje" id="bar-hoje" style="left:{p_ant:.1f}%;width:{p_novo-p_ant:.1f}%"></i></div>
    <small class="aguarda">{ic("relogio")}calculado pelo sistema; vale após a aprovação do engenheiro</small></div>
  <div class="acoes"><span class="cancel" role="button" data-ir="a">Cancelar</span><span class="conf" role="button" data-ir="c">{ic("check")}Registrar</span></div>
</div></div>'''

# Tela 3: meus registros, com a situação de cada apontamento
REGISTROS = [
    ("Alvenaria de vedação", "Alvenaria · Térreo", "hoje, 10:42", "42,00 m²", "pend", True, None),
    ("Tubulação de água fria", "Hidrossanitárias · Obra geral", "30/10", "12,00 m", "rej", False,
     "Trecho do banheiro ainda não executado; confira e corrija a quantidade."),
    ("Alvenaria de vedação", "Alvenaria · 1º pavimento", "30/10", "26,40 m²", "ok", True, None),
    ("Concreto de lajes", "Superestrutura · 1º pav.", "29/10", "4,50 m³", "ok", False, None),
    ("Alvenaria de vedação", "Alvenaria · Térreo", "28/10", "18,00 m²", "ok", True, None),
]
SIT = {"pend": ("relogio", "Aguardando aprovação"), "ok": ("ok", "Aprovado por M. Santos"), "rej": ("alerta", "Rejeitado")}
regs = ""
for item, etapa, quando, qtd, sit, foto, motivo in REGISTROS:
    icone, rotulo = SIT[sit]
    f = ic("foto", "ic fi") if foto else ""
    m = (f'<div class="mot"><b>Motivo:</b> {motivo}<div class="corr">{ic("lapis")}Corrigir</div></div>'
         if motivo else "")
    ids = ' id="pend-item"' if sit == "pend" else ""
    idq = ' id="pend-qtd"' if sit == "pend" else ""
    regs += f'''<div class="rg {sit}"><div class="rg-t"><b{ids}>{item}</b><span class="q"{idq}>{qtd}</span></div>
<small>{etapa} · {quando}</small><div class="st">{ic(icone)}{rotulo}{f}</div>{m}</div>'''

tela3 = f'''<div class="fone" data-tela="c">{status_bar()}
<div class="top"><div class="marca">{ic("logo")}</div><div><b>Meus registros</b><small>Sobrado Residencial</small></div></div>
<div class="cont">
  <div class="filtros"><span class="on" role="button" data-filtro="todos">Todos</span><span role="button" data-filtro="pend">Pendentes · 1</span><span role="button" data-filtro="rej">Rejeitados · 1</span></div>
  {regs}
  <p class="obs">Só os registros aprovados entram no acumulado das etapas.</p>
</div>
{nav("Meus registros")}</div>'''

CSS = r'''
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:100%;min-height:100vh}
body{font-family:"Segoe UI",Arial,sans-serif;background:#fff;color:#1d2733;font-size:14px;padding:24px 20px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.ic{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}
.palco{display:flex;align-items:center;justify-content:center;gap:22px}
.passo{display:flex;flex-direction:column;align-items:center;gap:8px}
.passo h4{font-size:19px;color:#33404c;display:flex;align-items:center;gap:9px}
.passo h4 span{width:30px;height:30px;border-radius:50%;background:#17594a;color:#fff;display:grid;place-items:center;font-size:17px;line-height:1;padding-bottom:3px;box-sizing:border-box}
.flecha{color:#8a95a1} .flecha .ic{width:34px;height:34px;stroke-width:1.6}
.fone{width:340px;height:700px;border:9px solid #1d2733;border-radius:34px;background:#eef1f4;overflow:hidden;display:flex;flex-direction:column;position:relative}
.sb{display:flex;justify-content:space-between;align-items:center;padding:6px 18px 4px;font-size:12px;background:#fff}
.sbi{display:flex;gap:3px;align-items:flex-end} .sbi i{width:3px;background:#1d2733;border-radius:1px}
.sbi i:nth-child(1){height:5px} .sbi i:nth-child(2){height:8px} .sbi i:nth-child(3){height:11px}
.sbi em{width:20px;height:10px;border:1.5px solid #1d2733;border-radius:3px;margin-left:5px;background:linear-gradient(90deg,#1d2733 70%,transparent 70%)}
.top{display:flex;align-items:center;gap:10px;background:#fff;padding:8px 14px 10px;border-bottom:1px solid #d8dee5}
.top b{display:block;font-size:15px} .top small{font-size:12px;color:#66727f}
.marca{width:32px;height:32px;border-radius:8px;background:#17594a;color:#fff;display:grid;place-items:center}
.marca .ic{width:19px;height:19px}
.av{margin-left:auto;width:30px;height:30px;border-radius:50%;background:#c9861a;color:#fff;display:grid;place-items:center;font-size:11px;font-weight:700}
.vt{width:22px;height:22px;color:#17594a;cursor:pointer;display:grid;place-items:center}
.cont{flex:1;padding:12px 14px;overflow:auto}
h2{font-size:17px} .sub{font-size:12.5px;color:#66727f;margin:2px 0 4px}
.gp{display:flex;align-items:center;gap:6px;font-size:12px;font-weight:700;color:#66727f;text-transform:uppercase;letter-spacing:.04em;margin:7px 2px 4px}
.gp .ic{width:14px;height:14px}
.et{background:#fff;border:1px solid #d8dee5;border-radius:10px;padding:6px 11px;margin-bottom:5px}
.et[role=button]{cursor:pointer} .et[role=button]:active{transform:scale(.99)}
.et.sel{border:2px solid #17594a;box-shadow:0 2px 8px rgba(23,89,74,.15)}
.et-t{display:flex;align-items:center;gap:6px} .et-t b{font-size:14.5px}
.pct{margin-left:auto;font-weight:700;font-variant-numeric:tabular-nums}
.chev{width:15px;height:15px;color:#8a95a1}
.bar{height:7px;background:#e6eaee;border-radius:4px;margin:5px 0 2px;position:relative;overflow:hidden}
.bar i{position:absolute;left:0;top:0;bottom:0;background:#17794f;border-radius:4px}
.et small{font-size:11.5px;color:#66727f}
.concl{display:flex;align-items:center;gap:6px;font-size:13px;color:#17794f;font-weight:600;padding:6px 4px}
.concl .ic{width:16px;height:16px} .concl .chev{margin-left:auto}
nav{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:auto auto;grid-auto-flow:column;justify-items:center;row-gap:2px;background:#fff;border-top:1px solid #d8dee5;padding:7px 8px 12px;font-size:11px;color:#66727f}
nav .ic{width:19px;height:19px} nav .at{color:#17594a;font-weight:700}
.ni{position:relative;display:grid;cursor:pointer} .ni.on{color:#17594a}
nav span[data-ir]{cursor:pointer}
.bdg{position:absolute;top:-5px;right:-9px;min-width:15px;height:15px;padding:0 4px;border-radius:8px;background:#b3261e;color:#fff;font-size:9.5px;font-style:normal;font-weight:700;display:grid;place-items:center}
.rej{color:#b3261e;font-weight:600}
.foto{display:flex;align-items:center;gap:7px;margin:2px 2px 0}
.th{width:44px;height:44px;border-radius:8px;flex:none;position:relative;background:repeating-linear-gradient(0deg,#b5654a 0 7px,#e9dfd6 7px 9px),#b5654a;border:1px solid #9a5640}
.th .x{position:absolute;top:-6px;right:-6px;width:17px;height:17px;border-radius:50%;background:#1d2733;color:#fff;display:grid;place-items:center}
.th .x .ic{width:11px;height:11px;stroke-width:3}
.th.add{background:#fff;border:1.5px dashed #8a95a1;color:#4f5b67;display:grid;place-items:center}
.th.add .ic{width:20px;height:20px}
.ft b{display:block;font-size:13px} .ft small{font-size:11.5px;color:#66727f}
.aguarda{display:flex;align-items:center;gap:5px;color:#9a5b00!important} .aguarda .ic{width:13px;height:13px;flex:none}
.filtros{display:flex;gap:6px;margin-bottom:9px}
.filtros span{font-size:12px;border:1px solid #d8dee5;background:#fff;border-radius:12px;padding:3px 10px;color:#4f5b67;font-weight:600;cursor:pointer}
.filtros span.on{background:#17594a;border-color:#17594a;color:#fff}
.rg{background:#fff;border:1px solid #d8dee5;border-left:4px solid #17794f;border-radius:9px;padding:7px 10px;margin-bottom:6px}
.rg.pend{border-left-color:#c9861a} .rg.rej{border-left-color:#b3261e}
.rg-t{display:flex;align-items:baseline;gap:6px} .rg-t b{font-size:13.5px}
.q{margin-left:auto;font-weight:700;font-size:13.5px;font-variant-numeric:tabular-nums}
.rg small{font-size:11.5px;color:#66727f}
.st{display:flex;align-items:center;gap:5px;font-size:12px;font-weight:600;color:#17794f;margin-top:3px}
.st .ic{width:14px;height:14px} .st .fi{margin-left:auto;color:#66727f}
.rg.pend .st{color:#9a5b00} .rg.rej .st{color:#b3261e}
.mot{font-size:12px;color:#33404c;background:#fbeceb;border-radius:6px;padding:5px 8px;margin-top:5px;line-height:1.35}
.corr{display:flex;align-items:center;justify-content:flex-end;gap:4px;margin-top:2px;color:#17594a;font-weight:700;font-size:12px;cursor:pointer}
.corr .ic{width:13px;height:13px}
.obs{font-size:11.5px;color:#66727f;margin:6px 2px 0;display:flex;gap:5px}
.rot{font-size:12px;font-weight:700;color:#66727f;text-transform:uppercase;letter-spacing:.04em;margin:4px 2px 5px}
.itens{display:flex;gap:6px;margin-bottom:9px}
.it{flex:1;background:#fff;border:1px solid #d8dee5;border-radius:9px;padding:6px 9px;cursor:pointer}
.it b{display:block;font-size:13px} .it small{font-size:12px;color:#66727f}
.it.sel{border:2px solid #17594a;background:#f0f8f3}
.acum{display:flex;justify-content:space-between;align-items:baseline;background:#fff;border-radius:9px;padding:8px 11px;margin-bottom:10px;border:1px solid #d8dee5}
.acum span{font-size:13px;color:#4f5b67} .acum b{font-size:15px} .acum small{font-weight:400;color:#66727f;font-size:12px}
.qtd{display:flex;align-items:center;justify-content:space-between;background:#fff;border:2px solid #17594a;border-radius:12px;padding:8px 10px}
.stp{width:40px;height:40px;border-radius:50%;background:#e3f3ea;color:#17594a;display:grid;place-items:center;cursor:pointer}
.stp .ic{width:20px;height:20px;stroke-width:2.6}
.val{text-align:center} .val b{font-size:34px;font-variant-numeric:tabular-nums;line-height:1} .val small{display:block;font-size:13px;color:#66727f}
.rapidos{display:flex;gap:6px;margin:8px 0 6px}
.rapidos span{flex:1;text-align:center;border:1px solid #d8dee5;background:#fff;border-radius:8px;padding:5px 0;font-weight:600;font-size:13px;color:#33404c;cursor:pointer}
.rapidos span.on{background:#17594a;border-color:#17594a;color:#fff}
.lim,.data{display:flex;align-items:center;gap:6px;font-size:12px;color:#66727f;margin:3px 2px}
.lim .ic,.data .ic{width:14px;height:14px}
.data{color:#33404c;font-size:13px;margin:8px 2px} .alt{margin-left:auto;color:#17594a;font-weight:600;font-size:12.5px}
.res{background:#fff;border:1px solid #d8dee5;border-radius:10px;padding:9px 11px;margin:6px 0 12px}
.res-t{display:flex;justify-content:space-between;align-items:baseline} .res-t span{font-size:13px;color:#4f5b67}
.res-t b{font-size:16px;color:#17594a}
.bar.g{height:9px} .bar .ant{background:#17794f} .bar .hoje{background:#7cc59f;border-radius:0 4px 4px 0}
.res small{font-size:11.5px;color:#66727f}
.acoes{display:flex;justify-content:flex-end;align-items:center;gap:8px}
.cancel{font-size:13.5px;color:#4f5b67;padding:9px 12px;cursor:pointer}
.conf{display:flex;align-items:center;gap:6px;background:#17594a;color:#fff;font-weight:600;border-radius:9px;padding:10px 16px;font-size:14px;cursor:pointer}
.conf .ic{width:17px;height:17px;stroke-width:2.6}
.dica{position:fixed;bottom:16px;left:50%;transform:translateX(-50%);background:#1d2733;color:#fff;font-size:13px;padding:8px 14px;border-radius:20px;opacity:.9;pointer-events:none;z-index:5}
.titulo-demo{font-size:15px;color:#66727f;margin-bottom:4px;text-align:center;width:100%}
body:not(.export) .flecha,body:not(.export) .passo h4{display:none}
body:not(.export) .passo{display:none}
body:not(.export) .passo.ativa{display:flex}
body:not(.export) .palco{flex-direction:column;gap:8px}
body.export .dica,body.export .titulo-demo{display:none}
'''

JS = r'''
<script>
(function(){
  const exportar = new URLSearchParams(location.search).has('export');
  if (exportar) { document.body.classList.add('export'); return; }

  const palco = document.getElementById('palco');
  const passos = [...palco.querySelectorAll('.passo')];
  function ir(id){
    passos.forEach(p => p.classList.toggle('ativa', p.dataset.passo === id));
  }
  ir('a');

  palco.addEventListener('click', e => {
    const alvo = e.target.closest('[data-ir]');
    if (alvo && alvo.dataset.ir) {
      if (alvo.classList.contains('conf') || alvo.closest('.conf')) {
        const q = document.getElementById('pend-qtd');
        if (q) q.textContent = fmt(estado.qtd) + ' ' + estado.un;
        const nome = document.getElementById('pend-item');
        const sel = document.querySelector('.it.sel b');
        if (nome && sel) nome.textContent = sel.textContent;
      }
      ir(alvo.dataset.ir);
      return;
    }

    const filtro = e.target.closest('[data-filtro]');
    if (filtro) {
      palco.querySelectorAll('.filtros span').forEach(s => s.classList.toggle('on', s === filtro));
      const f = filtro.dataset.filtro;
      palco.querySelectorAll('.rg').forEach(rg => {
        rg.style.display = (f === 'todos' || rg.classList.contains(f)) ? '' : 'none';
      });
      return;
    }

    const item = e.target.closest('[data-item]');
    if (item) {
      palco.querySelectorAll('.it').forEach(i => i.classList.toggle('sel', i === item));
      const itens = [
        {acum:61.2, total:120, un:'m²', qtd:42},
        {acum:6.4, total:18.4, un:'m', qtd:2}
      ];
      const d = itens[+item.dataset.item];
      estado.acum = d.acum; estado.total = d.total; estado.un = d.un; estado.qtd = d.qtd;
      pintar();
      return;
    }

    const delta = e.target.closest('[data-delta]');
    if (delta) { ajustar(+delta.dataset.delta); return; }
    const add = e.target.closest('[data-add]');
    if (add) {
      palco.querySelectorAll('.rapidos span').forEach(s => s.classList.toggle('on', s === add));
      ajustar(+add.dataset.add);
    }
  });

  const estado = {acum:61.2, total:120, un:'m²', qtd:42};
  const fmt = v => v.toLocaleString('pt-BR', {minimumFractionDigits:2, maximumFractionDigits:2});
  function pintar(){
    const max = Math.max(0, estado.total - estado.acum);
    estado.qtd = Math.max(0, Math.min(estado.qtd, max));
    const novo = estado.acum + estado.qtd;
    const pctAnt = estado.total ? estado.acum/estado.total*100 : 0;
    const pctNovo = estado.total ? novo/estado.total*100 : 0;
    const set = (id, v) => { const el = document.getElementById(id); if (el) el.textContent = v; };
    set('acum-val', fmt(estado.acum)); set('total-val', fmt(estado.total));
    set('acum-un', estado.un); set('total-un', estado.un); set('qtd-un', estado.un);
    set('max-un', estado.un); set('novo-un', estado.un);
    set('qtd-val', fmt(estado.qtd)); set('max-val', fmt(max));
    set('novo-val', fmt(novo)); set('novo-pct', pctNovo.toFixed(0));
    const ba = document.getElementById('bar-ant');
    const bh = document.getElementById('bar-hoje');
    if (ba) ba.style.width = pctAnt.toFixed(1) + '%';
    if (bh) { bh.style.left = pctAnt.toFixed(1) + '%'; bh.style.width = Math.max(0, pctNovo-pctAnt).toFixed(1) + '%'; }
  }
  function ajustar(n){ estado.qtd += n; pintar(); }
})();
</script>
'''

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>{CSS}</style></head><body>
<p class="titulo-demo">Apontamento · canteiro · clique para navegar</p>
<div class="palco" id="palco">
  <div class="passo ativa" data-passo="a"><h4><span>a</span>Escolha da etapa</h4>{tela1}</div>
  <div class="flecha">{ic("dir")}</div>
  <div class="passo" data-passo="b"><h4><span>b</span>Registro da quantidade e da foto</h4>{tela2}</div>
  <div class="flecha">{ic("dir")}</div>
  <div class="passo" data-passo="c"><h4><span>c</span>Situação dos registros</h4>{tela3}</div>
</div>
<div class="dica">Toque em Alvenaria → ajuste a quantidade → Registrar</div>
{JS}
</body></html>'''

Path(__file__).with_name("apontamento.html").write_text(html, encoding="utf-8")
print("novo", br(NOVO), f"{p_novo:.1f}%")
