# TC45S — Orçamentação e acompanhamento de obras

Sistema web de **orçamentação e acompanhamento de obras na construção civil com base SINAPI e integração de quantitativos de projeto**.

| | |
|---|---|
| **Curso** | Tecnologia em Análise e Desenvolvimento de Sistemas — UTFPR Câmpus Pato Branco |
| **Disciplina / etapa** | TC45S → TCC I (escrita e fechamento de escopo) |
| **Acadêmico** | Matheus Cardoso Pereira Santos |
| **Orientadora** | Prof. Soelaine Rodrigues Ascari |
| **Avaliador (proposta)** | Prof. Luis Cassiano Goularte Rista |
| **Repositório** | https://github.com/mazeta1910/TC45S-orcamentacao-acompanhamento-obras |
| **Licença do software** | MIT |
| **Status** | Proposta **aprovada** (set/2026). Próximo passo: TCC I — fechar escopo e reescrever objetivos específicos como etapas de desenvolvimento. |

## O que é o trabalho (versão mínima a entregar)

Sistema web de **código aberto** voltado a **obras de pequeno e médio porte** e a **engenheiros autônomos** (não a grandes construtoras), com:

1. **Orçamento** baseado na **SINAPI/PR** (mês de referência fixo) + cotações de terceiros + BDI simplificado  
2. **Quantitativos** por obra / pavimento / etapa, com vínculo **1:N** (um quantitativo → várias linhas de orçamento)  
3. **Plano de etapas** com datas previstas + cronograma gráfico simples  
4. **Apontamento de avanço físico** no canteiro (interface web adaptada a celular)  
5. **Portal do cliente** (somente leitura): avanço, cronograma e curva planejado × realizado  
6. **Indicadores de prazo** (planejado × realizado); custo **realizado** fica fora do núcleo obrigatório  

Continuidade do TFG de Engenharia Civil do autor (SANTOS, 2022): da diagnóstico (subestimação dos SI na construção) para o artefato de software em ADS.

## Stack prevista

- Backend: **Java / Spring Boot** / PostgreSQL (JPA)  
- Frontend: React (Vite / TypeScript), interface responsiva  
- Implantação de demonstração: Docker  
- Código: MIT (sem redistribuir a planilha SINAPI completa no Git)  

> **Por que Java:** o curso de ADS na UTFPR não possui disciplina de Python; a stack alinha-se à formação do acadêmico e facilita a defesa.

## Documentação para agentes e continuidade

Leia nesta ordem:

1. [`docs/CONTEXT-FOR-AGENTS.md`](docs/CONTEXT-FOR-AGENTS.md) — handoff completo  
2. [`docs/ESCOPO-MVP.md`](docs/ESCOPO-MVP.md) — o que entra / não entra / extensões  
3. [`docs/FEEDBACK-PROPOSTA.md`](docs/FEEDBACK-PROPOSTA.md) — feedback da banca (set/2026)  
4. [`docs/OBJETIVOS-TCC-I.md`](docs/OBJETIVOS-TCC-I.md) — objetivos específicos reescritos como etapas (para o TCC I)  
5. Fontes oficiais em [`docs/sources/`](docs/sources/) — PDF da proposta enviada e PDF do Overleaf  

> **Não alterar** o PDF da proposta já enviada/aprovada. Ajustes de objetivos e escopo vão para o **TCC I** (monografia Overleaf + docs deste repositório).

## Estrutura

```text
TC45S-orcamentacao-acompanhamento-obras/
├── README.md
├── LICENSE
├── docs/
│   ├── CONTEXT-FOR-AGENTS.md
│   ├── ESCOPO-MVP.md
│   ├── FEEDBACK-PROPOSTA.md
│   ├── OBJETIVOS-TCC-I.md
│   ├── PROPOSTA-ORIENTACAO.md   # rascunho de trabalho (não substitui o PDF enviado)
│   ├── sources/                 # PDFs oficiais (proposta + Overleaf)
│   └── _extract/                # texto extraído dos PDFs (consulta rápida)
├── backend/                     # (a criar) API Spring Boot
└── frontend/                    # (a criar) React (Vite)
```

## Fora do escopo (núcleo)

- App nativo iOS/Android  
- Plugin BIM (Revit/AutoCAD etc.)  
- eSocial / SPED  
- IoT  
- Cálculo de remuneração / folha  
- ERP completo (compras/estoque/RH como entrega obrigatória)  
- SINAPI de outras UFs ou seletor de UF no MVP  
- Redistribuir a base SINAPI completa no repositório  
