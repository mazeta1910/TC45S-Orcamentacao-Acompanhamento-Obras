# -*- coding: utf-8 -*-
"""Preenche o Modelo de Proposta de TCC da UTFPR com o conteúdo do projeto."""
from copy import deepcopy
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Pt

BASE = r"C:\Users\mathe\OneDrive\Documentos\PROJETOS\TC45S-orcamentacao-acompanhamento-obras\docs\Modelo_Proposta_TCC_base.docx"
OUT = r"C:\Users\mathe\OneDrive\Documentos\PROJETOS\TC45S-orcamentacao-acompanhamento-obras\docs\PROPOSTA-TCC-Matheus-Santos.docx"


def set_runs_text(paragraph, text, bold=None):
    """Substitui o texto do parágrafo preservando o estilo do primeiro run, se houver."""
    if paragraph.runs:
        first = paragraph.runs[0]
        for run in paragraph.runs[1:]:
            run.text = ""
        first.text = text
        if bold is not None:
            first.bold = bold
    else:
        run = paragraph.add_run(text)
        if bold is not None:
            run.bold = bold


def clear_and_write(paragraph, text, bold=None):
    set_runs_text(paragraph, text, bold=bold)


def set_cell_text(cell, text):
    # limpa parágrafos extras
    for i, p in enumerate(cell.paragraphs):
        if i == 0:
            clear_and_write(p, text)
        else:
            clear_and_write(p, "")


def add_rows(table, n):
    for _ in range(n):
        table.add_row()


def fill_materials(table):
    rows = [
        ("Ferramenta / Tecnologia", "Versão", "Finalidade"),
        ("Java", "21 LTS (ou 17+)", "Linguagem do backend"),
        ("Spring Boot", "3.x", "API REST e injeção de dependências"),
        ("Spring Data JPA / Hibernate", "estável", "Persistência PostgreSQL"),
        ("Spring Security", "estável", "Autenticação e autorização"),
        ("Apache POI (ou equivalente)", "estável", "Importação da planilha SINAPI"),
        ("PostgreSQL", "16+", "Banco de dados relacional"),
        ("Maven ou Gradle", "estável", "Build do backend"),
        ("React / TypeScript / Vite", "18+ / 5+ / 5+", "Interface web (SPA) responsiva"),
        ("Node.js", "20 LTS+", "Runtime de build do frontend"),
        ("Git / GitHub", "—", "Versionamento e repositório público (MIT)"),
        ("Cursor IDE + IAG", "atual", "Ambiente de desenvolvimento e apoio à concepção/redação (revisado pelo autor)"),
        ("Draw.io", "web/desktop", "Modelagem UML, ER e arquitetura"),
        ("Figma (ou equivalente)", "web", "Prototipação de telas"),
        ("JUnit / Spring Boot Test / Vitest", "estável", "Testes automatizados"),
        ("Docker (opcional)", "estável", "Containerização para demonstração"),
        ("AltoQi Eberick", "licença do autor", "Exportação de quantitativos no estudo de caso"),
        ("Planilha SINAPI/PR (Caixa/IBGE)", "Paraná; mês fixo", "Base oficial de custos (importação local)"),
    ]
    # garantir linhas
    while len(table.rows) < len(rows):
        table.add_row()
    for i, (a, b, c) in enumerate(rows):
        set_cell_text(table.rows[i].cells[0], a)
        set_cell_text(table.rows[i].cells[1], b)
        set_cell_text(table.rows[i].cells[2], c)
    # remover linhas extras
    while len(table.rows) > len(rows):
        tr = table.rows[-1]._tr
        tr.getparent().remove(tr)


def fill_cronograma(table):
    """
    Quadro 2 do modelo: Jan..Dez.
    Período do TCC: Ago/2026–Jul/2027.
    Ago–Dez = 2026; Jan–Jul = 2027.
    Índices de coluna: 0=Atividade, 1=Jan ... 12=Dez
    """
    # map month name -> col
    meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
    col = {m: i + 1 for i, m in enumerate(meses)}

    atividades = [
        ("Pesquisa bibliográfica e trabalhos relacionados", ["Ago", "Set", "Out", "Jan"]),
        ("Requisitos, casos de uso e alinhamento com orientador(a)", ["Ago", "Set"]),
        ("Spike SINAPI (formato, volume, política de versão)", ["Set", "Out"]),
        ("Modelagem UML/ER, arquitetura e protótipos", ["Set", "Out", "Nov"]),
        ("Autenticação, obras, pavimentos e etapas", ["Out", "Nov"]),
        ("Importação SINAPI e orçamento (obj. 1 e 3)", ["Nov", "Dez", "Jan"]),
        ("Quantitativos e vínculo 1:N (obj. 2 e 4)", ["Dez", "Jan", "Fev"]),
        ("Cronograma físico / Gantt e EVM (obj. 5 e 8)", ["Jan", "Fev"]),
        ("Apontamento de avanço mobile (obj. 6)", ["Fev", "Mar"]),
        ("Portal do cliente (obj. 7)", ["Mar", "Abr"]),
        ("Extensões condicionais (compras, horas, PWA)", ["Abr", "Mai"]),
        ("Avaliação (estudo de caso e usabilidade)", ["Mai", "Jun"]),
        ("Redação da monografia (contínua)", ["Ago", "Set", "Out", "Nov", "Dez", "Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul"]),
        ("Revisão final, defesa e entrega", ["Jul"]),
    ]

    # Header rows 0-1 já existem no modelo; dados começam na row 2
    needed = 2 + len(atividades)
    while len(table.rows) < needed:
        table.add_row()

    # garantir cabeçalho dos meses na row 1
    set_cell_text(table.rows[1].cells[0], "Atividades")
    for i, m in enumerate(meses):
        set_cell_text(table.rows[1].cells[i + 1], m)

    for ri, (nome, marks) in enumerate(atividades):
        row = table.rows[ri + 2]
        set_cell_text(row.cells[0], nome)
        for m in meses:
            set_cell_text(row.cells[col[m]], "X" if m in marks else "")

    while len(table.rows) > needed:
        tr = table.rows[-1]._tr
        tr.getparent().remove(tr)


def main():
    doc = Document(BASE)
    p = doc.paragraphs

    # Título
    clear_and_write(
        p[4],
        "Sistema web de orçamentação e acompanhamento de obras na construção civil "
        "com base SINAPI e integração de quantitativos de projeto",
    )

    # Metadados
    clear_and_write(p[7], "Acadêmico(a): Matheus Cardoso Pereira Santos")
    clear_and_write(p[8], "Orientador(a): (a definir)")
    clear_and_write(p[9], "Coorientador(a) (se houver): —")

    # INTRODUÇÃO — substituir instruções pelo texto
    clear_and_write(p[11], "1. INTRODUÇÃO", bold=True)
    intro = [
        (
            "Nas últimas décadas, intensificou-se a tese de que o trabalho humano estaria em retração "
            "diante do capitalismo maquínico e digital (ANTUNES, 2020). Pode-se afirmar que a sociedade "
            "vive o contexto da Quarta Revolução Industrial, caracterizada pela digitalização e pelo "
            "aumento do uso de sistemas de informação no processo produtivo (HALLWARD-DRIEMEIER; NAYYAR, 2018)."
        ),
        (
            "Enquanto diversos setores avançam na adoção de soluções digitais, a construção civil permanece "
            "entre as mais atrasadas em digitalização (McKINSEY GLOBAL INSTITUTE, 2016). No Brasil, em obras "
            "de pequeno e médio porte, o engenheiro costuma ter baixo controle do andamento em tempo quase "
            "real, dependendo de visitas ao canteiro ou de relatos informais do mestre de obras. O cliente "
            "convive com opacidade quanto ao avanço físico, às compras e à equipe. Softwares proprietários "
            "de projeto e gestão, por sua vez, apresentam custo elevado para recém-formados e pequenas empresas."
        ),
        (
            "No Trabalho Final de Graduação em Engenharia Civil (SANTOS, 2022), o autor diagnosticou que a "
            "construção civil, ao subestimar o papel dos sistemas de informação, compromete a produtividade. "
            "O presente TCC, em Análise e Desenvolvimento de Sistemas, parte desse diagnóstico e materializa "
            "uma resposta em software."
        ),
        (
            "A questão central é: como desenvolver um sistema web livre capaz de apoiar a orçamentação e o "
            "acompanhamento de obras — com base SINAPI, quantitativos de projeto, apontamento no canteiro e "
            "portal ao cliente — reduzindo a fragmentação entre planilhas, mensagens informais e ferramentas "
            "caras, sem substituir softwares de projeto nem sistemas oficiais de obrigação acessória?"
        ),
        (
            "Propõe-se, assim, desenvolver e avaliar um MVP de sistema web livre de orçamentação e "
            "acompanhamento de obras, com SINAPI em versão fixa de mês/UF, vínculo 1:N entre quantitativos e "
            "linhas de orçamento, cronograma físico com baseline, apontamento responsivo no canteiro e portal "
            "transparente ao cliente com métricas EVM simplificadas. Declara-se o uso de IAG (Cursor) na "
            "concepção e redação preliminar desta proposta, com revisão e responsabilidade integral do autor "
            "(Portaria CNPq nº 2.664/2026, art. 9º)."
        ),
    ]
    clear_and_write(p[12], intro[0])
    clear_and_write(p[13], intro[1])
    clear_and_write(p[14], intro[2])
    clear_and_write(p[15], intro[3])
    clear_and_write(p[16], intro[4])

    # OBJETIVOS
    clear_and_write(p[17], "2. OBJETIVOS", bold=True)
    clear_and_write(
        p[18],
        "Os objetivos definem o que se pretende alcançar com o trabalho: desenvolver e avaliar um MVP "
        "de sistema web de orçamentação e acompanhamento de obras na construção civil.",
    )
    clear_and_write(p[19], "")  # remove exemplo

    clear_and_write(p[21], "2.1 Objetivo Geral", bold=True)
    clear_and_write(
        p[22],
        "Desenvolver e avaliar um MVP de sistema web livre de orçamentação e acompanhamento de obras "
        "na construção civil, com base SINAPI, integração de quantitativos de projeto, cronograma físico "
        "simplificado, apontamento de avanço e portal transparente ao cliente.",
    )

    clear_and_write(p[24], "2.2 Objetivos Específicos", bold=True)
    especificos = (
        "MVP: (1) importar e consultar a SINAPI com versão de referência fixa (mês/UF) e montar orçamento "
        "com BDI simplificado; (2) estruturar quantitativos por obra, pavimento e etapa construtiva "
        "(Eberick/CSV/manual); (3) permitir linhas SINAPI e cotação de terceiros; (4) vincular cada "
        "quantitativo a uma ou mais linhas de orçamento (relação 1:N), com regras de unidade/quantidade; "
        "(5) definir cronograma físico (baseline) e Gantt simples; (6) apontar avanço no canteiro por "
        "interface responsiva; (7) oferecer portal do cliente somente leitura com curva físico-financeira "
        "simplificada; (8) expor desvio de prazo/custo via EVM simplificado (PV, EV, AC).\n\n"
        "Extensões condicionais (se o MVP estiver estável): (9) compras, fornecedores e estoque; "
        "(10) registro de jornada e consolidação de horas por tipo de vínculo, sem cálculo de remuneração; "
        "(11) notificações por e-mail e composição própria no orçamento."
    )
    clear_and_write(p[25], especificos)

    # JUSTIFICATIVA
    clear_and_write(p[27], "3. JUSTIFICATIVA", bold=True)
    just = [
        (
            "O objeto do trabalho é um sistema web de orçamentação e acompanhamento de obras de pequeno e "
            "médio porte. O MVP integra quantitativos (pavimento e etapa), orçamento híbrido (SINAPI + "
            "terceiros) com vínculo 1:N, cronograma físico com baseline, apontamento de avanço e portal ao "
            "cliente com EVM simplificado. Extensões (compras/estoque, horas de jornada, notificações) só "
            "entram após o núcleo estar validável."
        ),
        (
            "A forma de resolução combina método iterativo e incremental (com spike técnico precoce da "
            "SINAPI), modelagem de domínio (separação quantitativo/orçamento, cardinalidade 1:N, agrupamento "
            "duplo pavimento×etapa) e arquitetura web em camadas (React, Spring Boot, PostgreSQL). A integração "
            "com ferramentas de projeto ocorre por arquivos intermediários. O repositório será MIT, sem "
            "redistribuir a planilha SINAPI completa."
        ),
        (
            "Justifica-se o desenvolvimento pela fragmentação informacional típica de planilhas, mensagens "
            "informais e ERPs caros; pela continuidade do TFG do autor (SANTOS, 2022); e pela aplicabilidade "
            "dos conhecimentos do curso de ADS (requisitos, modelagem, full stack e avaliação). Não se "
            "pretende inovação teórica, e sim um artefato livre, didático e integrado adequado a obras de "
            "pequeno porte e à formação acadêmica."
        ),
    ]
    clear_and_write(p[28], just[0])
    clear_and_write(p[29], just[1])
    clear_and_write(p[30], just[2])

    # MATERIAIS
    clear_and_write(p[32], "4. MATERIAIS", bold=True)
    clear_and_write(
        p[33],
        "Serão utilizadas as ferramentas e tecnologias listadas no Quadro 1, cobrindo desde a definição "
        "dos requisitos até a implantação e a avaliação do sistema. Inclui-se o uso de Inteligência "
        "Artificial Generativa (IAG) via Cursor IDE como apoio à concepção, organização de requisitos e "
        "redação/revisão de rascunhos — sempre com revisão e responsabilidade do autor.",
    )
    clear_and_write(p[34], "")
    clear_and_write(p[36], "Quadro 1 – Lista de ferramentas e tecnologias")
    clear_and_write(p[37], "Fonte: Autoria própria (2026).")

    # ESCOPO
    clear_and_write(p[39], "5. ESCOPO", bold=True)
    escopo = [
        (
            "O sistema deve apoiar a orçamentação e o acompanhamento de obras na construção civil de "
            "pequeno e médio porte. O acesso dos usuários (engenheiro, mestre de obras, cliente e "
            "administrador) deve ocorrer por meio de aplicação web responsiva, utilizável em computador, "
            "celular ou tablet, sem aplicativo nativo."
        ),
        (
            "No MVP, o engenheiro poderá cadastrar obras, pavimentos e etapas; importar a SINAPI com "
            "referência fixa de mês/UF; montar orçamento com linhas SINAPI e cotação de terceiros; "
            "estruturar quantitativos e vinculá-los em relação 1:N às linhas de orçamento; definir "
            "cronograma físico (baseline) com Gantt simples; e acompanhar métricas EVM. O mestre de obras "
            "poderá apontar o percentual realizado, o restante e a última atividade. O cliente terá portal "
            "somente leitura com avanço e curva físico-financeira simplificada."
        ),
        (
            "Extensões condicionais (após o MVP): compras e estoque; consolidação de horas por vínculo "
            "sem cálculo de remuneração; notificações por e-mail; PWA com fila offline; composição própria. "
            "Fora do escopo: app nativo; plugin BIM; eSocial/SPED; IoT/RFID; cálculo automático de "
            "remuneração; redistribuição da base SINAPI completa no repositório MIT."
        ),
    ]
    clear_and_write(p[40], escopo[0])
    clear_and_write(p[41], escopo[1])
    clear_and_write(p[42], escopo[2])
    clear_and_write(p[43], "")
    clear_and_write(p[44], "")
    clear_and_write(p[45], "")

    # CRONOGRAMA
    clear_and_write(p[47], "6. CRONOGRAMA", bold=True)
    clear_and_write(
        p[48],
        "O trabalho está previsto para cerca de 12 meses (agosto/2026 a julho/2027). No Quadro 2, "
        "os meses de agosto a dezembro correspondem a 2026 e os de janeiro a julho a 2027. A marcação "
        "“X” indica o mês de execução. A pesquisa bibliográfica concentra-se no início; a redação da "
        "monografia ocorre ao longo de todo o período. As atividades de desenvolvimento relacionam-se "
        "aos objetivos específicos (seção 2.2).",
    )
    clear_and_write(p[50], "Quadro 2 – Cronograma")
    clear_and_write(
        p[51],
        "Fonte: Autoria própria (2026). Nota: Ago–Dez = 2026; Jan–Jul = 2027.",
    )

    # REFERÊNCIAS — deixar para o autor
    clear_and_write(p[53], "REFERÊNCIAS", bold=True)
    clear_and_write(
        p[54],
        "(A preencher pelo autor. Incluir as obras citadas no texto, em conformidade com as normas "
        "da UTFPR / ABNT.)",
    )

    # Tabelas
    fill_materials(doc.tables[1])
    fill_cronograma(doc.tables[2])

    doc.save(OUT)
    print("OK:", OUT)


if __name__ == "__main__":
    main()
