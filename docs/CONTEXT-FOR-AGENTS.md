# Contexto para agentes de IA / continuidade do TCC

**Última atualização:** 16 set. 2026  
**Público:** qualquer agente ou colaborador que for continuar o trabalho a partir deste repositório.

## 1. Identidade do projeto

| Campo | Valor |
|---|---|
| Título | Sistema web de orçamentação e acompanhamento de obras na construção civil com base SINAPI e integração de quantitativos de projeto |
| Autor | Matheus Cardoso Pereira Santos |
| Curso | ADS — UTFPR Pato Branco |
| Orientadora | Prof. Soelaine Rodrigues Ascari |
| Avaliador da proposta | Prof. Luis Cassiano Goularte Rista |
| Repo GitHub | https://github.com/mazeta1910/TC45S-orcamentacao-acompanhamento-obras |
| Licença do software | MIT |
| Fase atual | Proposta **aprovada**. Entrar em **TCC I** (escrita + fechamento de escopo). |

## 2. Fontes oficiais neste repositório

| Arquivo | O que é |
|---|---|
| [`sources/PROPOSTA-TCC-Matheus-Santos-enviada.pdf`](sources/PROPOSTA-TCC-Matheus-Santos-enviada.pdf) | Proposta enviada à orientadora/avaliador (não reescrever; histórico oficial) |
| [`sources/Overleaf-Projeto-TCC-Matheus-C-P-Santos.pdf`](sources/Overleaf-Projeto-TCC-Matheus-C-P-Santos.pdf) | Export atual do Overleaf (monografia em construção; ainda mistura template UTFPR + texto real no resumo/intro) |
| [`_extract/proposta.txt`](_extract/proposta.txt) | Texto extraído da proposta (consulta rápida) |
| [`_extract/overleaf.txt`](_extract/overleaf.txt) | Texto extraído do Overleaf (consulta rápida) |
| [`FEEDBACK-PROPOSTA.md`](FEEDBACK-PROPOSTA.md) | Feedback textual da banca (set/2026) |
| [`ESCOPO-MVP.md`](ESCOPO-MVP.md) | Escopo fechado do que **deve** ser entregue |
| [`OBJETIVOS-TCC-I.md`](OBJETIVOS-TCC-I.md) | Objetivos específicos reescritos como **etapas de desenvolvimento** (pedido da orientadora) |

## 3. Decisões de produto já consolidadas

1. **Público-alvo:** obras de pequeno/médio porte e engenheiros autônomos — **não** grandes construtoras.  
2. **SINAPI/PR apenas** no MVP (mês fixo). Outras UFs = extensão.  
3. **Orçamento total** da obra: SINAPI/PR + quantitativos + cotações de terceiros + BDI simplificado.  
4. **Vínculo 1:N:** um item de quantitativo → várias linhas de orçamento.  
5. **Apontamento no canteiro** = avanço físico por celular (web responsiva). **Não** é estoque/folha no MVP.  
6. **Portal do cliente** = somente leitura: % por etapa, cronograma, curva planejado × realizado, linguagem simples.  
7. **Indicadores no MVP:** prazo (planejado × realizado / IDP-SPI). **Custo realizado** só com extensão (compras) ou lançamento manual.  
8. **Código aberto MIT**; planilha SINAPI **não** vai no Git.  
9. **Avaliação:** obra fictícia no Eberick + usabilidade (6–10 pessoas) + testes automatizados; LGPD.  
10. Extensões (compras, horas, offline, e-mail, outras UFs) são **opcionais** e **não** devem constar como objetivos obrigatórios.  
11. **Backend em Java/Spring Boot** (não Python/FastAPI), alinhado ao currículo ADS sem Python.

## 4. O que a banca pediu para o TCC I (não para reabrir a proposta)

- Reescrever **objetivos específicos** como etapas de desenvolvimento/validação (não lista de features com nomes de software).  
- Remover extensões condicionais da lista de objetivos.  
- Unificar itens; afunilar e organizar o escopo.  
- Manter a contribuição científica (já considerada adequada/aprovada).

Ver detalhes em [`FEEDBACK-PROPOSTA.md`](FEEDBACK-PROPOSTA.md) e a proposta de redação em [`OBJETIVOS-TCC-I.md`](OBJETIVOS-TCC-I.md).

## 5. Estado do Overleaf (set/2026)

- Capa, resumo, abstract e início da introdução já refletem o tema.  
- Muitas seções ainda são **template** UTFPR (exemplos de biblioteca, tabelas fictícias, agradecimentos modelo).  
- Próximo trabalho de escrita: limpar template, consolidar introdução/objetivos/justificativa/metodologia alinhados ao escopo MVP e ao feedback.

## 6. Stack e implementação

- Ainda **sem** `backend/` e `frontend/` implementados neste repo (estrutura prevista no README).  
- Stack alvo: **Java / Spring Boot** + React/Vite + PostgreSQL + Docker.  
- **Decisão (set/2026):** backend em Java (não Python/FastAPI), porque o curso de ADS na UTFPR **não tem disciplina de Python** — reduz risco na defesa e alinha materiais/metodologia à formação do acadêmico.  
- Importação da planilha SINAPI: Apache POI (ou equivalente) no backend Java.  
- IAG (Cursor) foi usada na concepção/redação da proposta, com revisão do autor (Portaria CNPq nº 2.664/2026).  

> A proposta PDF enviada ainda pode citar FastAPI em algum trecho histórico; no TCC I / Overleaf e neste repo, a stack oficial é **Java/Spring Boot**.

## 7. Regras para o próximo agente

1. **Não** alterar o PDF da proposta enviada em `docs/sources/`.  
2. Preferir atualizar `ESCOPO-MVP.md`, `OBJETIVOS-TCC-I.md` e a monografia Overleaf.  
3. Não expandir o MVP (compras, RH, multi-UF, PWA offline) sem pedido explícito do autor.  
4. Não inventar referências bibliográficas; citar só fontes autorizadas pelo autor.  
5. Responder e documentar em **português**.  
6. Não criar commits a menos que o autor peça.  
7. Manter a stack oficial **Java/Spring Boot** + React + PostgreSQL (não reintroduzir FastAPI/Python sem pedido explícito).
