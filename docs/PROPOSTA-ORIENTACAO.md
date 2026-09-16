# Proposta de Trabalho de Conclusão de Curso — TC45S

> **Status (set/2026):** rascunho de elaboração. A versão **oficial enviada** está em [`sources/PROPOSTA-TCC-Matheus-Santos-enviada.pdf`](sources/PROPOSTA-TCC-Matheus-Santos-enviada.pdf) (aprovada).  
> Para o TCC I, usar [`OBJETIVOS-TCC-I.md`](OBJETIVOS-TCC-I.md), [`ESCOPO-MVP.md`](ESCOPO-MVP.md) e [`FEEDBACK-PROPOSTA.md`](FEEDBACK-PROPOSTA.md). **Não** trate este `.md` como documento a reenviar.

**Ministério da Educação**  
**Universidade Tecnológica Federal do Paraná**  
**Câmpus Pato Branco**  
Departamento Acadêmico de Informática  
Curso de Tecnologia em Análise e Desenvolvimento de Sistemas

---

## Título

**Sistema web de orçamentação e acompanhamento de obras na construção civil com base SINAPI e integração de quantitativos de projeto**

| | |
|---|---|
| **Acadêmico** | Matheus Cardoso Pereira Santos |
| **Orientador(a)** | Prof. Soelaine Rodrigues Ascari |
| **Coorientador(a)** | — |
| **Repositório** | https://github.com/mazeta1910/TC45S-orcamentacao-acompanhamento-obras |
| **Data** | agosto de 2026 |

**Declaração de uso de Inteligência Artificial Generativa (IAG):** na elaboração desta proposta, o autor utilizou assistente de IAG integrado ao ambiente de desenvolvimento (Cursor), nas fases de **concepção** e **redação** preliminar. O conteúdo foi **revisado, editado e assumido integralmente pelo autor**. Conforme Portaria CNPq nº 2.664, de 6 de março de 2026 (DOU), art. 9º — declaração de ferramenta e finalidade; responsabilidade integral pelo conteúdo final. Eventuais normas complementares da UTFPR sobre IAG serão observadas quando indicadas pela orientação.

---

## 1. INTRODUÇÃO

Nas últimas décadas, intensificou-se a tese de que o trabalho humano estaria em retração diante do capitalismo maquínico e digital (ANTUNES, 2020). Pode-se afirmar que a sociedade vive o contexto da Quarta Revolução Industrial, caracterizada pela digitalização e pelo aumento do uso de sistemas de informação no processo produtivo (HALLWARD-DRIEMEIER; NAYYAR, 2018).

**Cenário da construção civil.** Diversos setores avançam na adoção de soluções digitais, mas a construção civil permanece entre os que menos evoluem nesse aspecto — tendência já registrada em 2016 (McKINSEY GLOBAL INSTITUTE, 2016) e reafirmada em publicações recentes: o setor de arquitetura, engenharia e construção (AEC, do inglês *Architecture, Engineering and Construction*) continua entre os mais lentos a digitalizar e inovar (McKINSEY & COMPANY, 2023); a produtividade da construção cresceu cerca de 10% (0,4% ao ano) entre 2000 e 2022, frente a cerca de 90% na indústria (3,0% ao ano) (McKINSEY & COMPANY, 2024); e o atraso estrutural persiste mesmo diante de novas tecnologias, como a inteligência artificial (McKINSEY & COMPANY, 2026). No Brasil, uma pesquisa nacional com 130 incorporadoras e construtoras indicou que cerca de 70% a 72% das empresas ainda estão nos estágios inicial ou tradicional de maturidade digital, com parte do setor operando sem processos integrados (BIM FÓRUM BRASIL, 2025). Em obras de **pequeno porte** e entre **engenheiros autônomos**, a gestão costuma recair sobre **planilhas eletrônicas** e registros dispersos (WhatsApp, anotações em papel). Isso gera falta de padrão, retrabalho e risco de perda de dados. O profissional responsável pela obra frequentemente só obtém visão atualizada do avanço físico — percentual concluído por etapa, ocorrências no canteiro, desvios de prazo — quando visita o canteiro ou recebe relatos do mestre de obras; ou seja, não dispõe de acompanhamento contínuo e consolidado em um único sistema. O **cliente da obra**, por sua vez, tende a não ter transparência: não visualiza com clareza quanto já foi executado, como anda o cronograma (muitas vezes desatualizado), quais etapas consomem mais recursos ou como evolui o custo em relação ao previsto. A comunicação entre engenheiro, empreiteiro e cliente pode ser dificultada por linguagem técnica e por canais informais.

**Soluções existentes no mercado.** Há sistemas integrados de gestão — frequentemente classificados como planejamento de recursos empresariais (ERP, do inglês *Enterprise Resource Planning*) —, como o Sienge, voltados a construtoras de maior porte, com custo de licenciamento e implantação elevado para pequenas empresas e profissionais autônomos. Ferramentas como o OrçaFascio concentram-se na **precificação e orçamentação**, mas em geral não integram, no mesmo produto, apontamento de avanço no canteiro e **portal ao cliente** com linguagem acessível. Quando existem painéis para o cliente, costumam exigir interpretação técnica ou estar atrelados a ecossistemas fechados e pagos.

**Tabelas de referência e proposta deste trabalho.** Na construção civil brasileira, tabelas oficiais de custos auxiliam a estimar preços de insumos e composições. O **Sistema Nacional de Pesquisa de Custos e Índices da Construção Civil (SINAPI)**, mantido pela Caixa Econômica Federal com metodologia do Instituto Brasileiro de Geografia e Estatística (IBGE), é referência amplamente utilizada em orçamentos públicos e privados (CAIXA ECONÔMICA FEDERAL, 2026). Neste Trabalho de Conclusão de Curso (TCC), adota-se a **SINAPI/PR** (Paraná), com mês de referência fixo, por alinhamento ao contexto regional da UTFPR e por simplificar a importação da base.

Propõe-se desenvolver e avaliar uma **versão mínima viável** de **sistema web de código aberto** (licença MIT) voltado a **obras de pequeno e médio porte** e a **engenheiros autônomos** — não a grandes construtoras. O sistema deve: **(a)** montar o **orçamento total da obra** a partir da SINAPI/PR, de quantitativos de projeto (exportados do Eberick ou planilha) e de cotações de terceiros, com **benefícios e despesas indiretas (BDI)** simplificados; **(b)** registrar **avanço físico** no canteiro (percentual por etapa), comparando o **planejado versus o realizado** no cronograma; **(c)** na versão mínima, o acompanhamento **financeiro** limita-se ao **custo previsto** (orçamento); indicadores de **custo realizado** por etapa dependem de extensão futura (compras/estoque) ou de lançamento manual simplificado; **(d)** o **apontamento no canteiro** — e não um módulo completo de “operação de canteiro” com estoque e folha de pagamento — permite ao mestre de obras informar avanço por celular; **(e)** o **portal do cliente** (somente leitura) exibe avanço por etapa, cronograma simplificado e curva do planejado versus o realizado, em linguagem não técnica. O escopo condicional e a ordem de entrega buscam responder à preocupação com prazo: o núcleo integrado precede extensões (compras, horas, offline).

No Trabalho Final de Graduação em Engenharia Civil (SANTOS, 2022), o autor diagnosticou a subestimação dos sistemas de informação na construção civil. O presente TCC, em Análise e Desenvolvimento de Sistemas, materializa uma resposta em software.

A questão central é: como desenvolver um sistema web de código aberto capaz de apoiar a orçamentação e o acompanhamento de obras — com base na SINAPI/PR, quantitativos de projeto, apontamento no canteiro e portal ao cliente — reduzindo a fragmentação entre planilhas, mensagens informais e ferramentas caras, sem substituir softwares de projeto nem sistemas oficiais de obrigação acessória?

---

## 2. OBJETIVOS

### 2.1 Objetivo geral

Desenvolver e avaliar uma versão mínima viável de sistema web de **código aberto** (licença MIT) para orçamentação e acompanhamento de obras na construção civil, com base na **SINAPI/PR**, integração de quantitativos de projeto, plano de etapas com datas previstas, apontamento de avanço e portal transparente ao cliente.

### 2.2 Objetivos específicos

**Versão mínima viável:**

1. **Importação e consulta SINAPI/PR:** validar formato e importar a base do Paraná (mês fixo); permitir busca de composições e insumos para montagem do orçamento com BDI simplificado.
2. **Quantitativos de projeto:** cadastrar ou importar quantitativos por obra, pavimento e etapa (Eberick e/ou planilha/manual).
3. **Orçamento híbrido:** incluir linhas precificadas pela SINAPI e linhas de cotação de terceiros (esquadrias, itens especiais).
4. **Vínculo quantitativo–orçamento:** associar cada item de quantitativo a uma ou mais linhas de orçamento, com conversão explícita de unidade quando necessário.
5. **Cronograma e prazo:** definir plano de etapas com datas previstas e exibir avanço em cronograma gráfico (Gantt) simples.
6. **Apontamento no canteiro:** interface adaptada a celular para registrar percentual executado, restante e última atividade por etapa.
7. **Portal do cliente:** visão somente leitura com percentual de avanço por etapa, cronograma simplificado e curva do planejado versus o realizado, sem jargão técnico.
8. **Indicadores de prazo:** calcular desvio de prazo (incluindo índice de desempenho de prazo — IDP, ou SPI — *Schedule Performance Index*) com base no planejado versus o realizado (OLIVEIRA; PISSOLATO FILHO, 2023). Indicadores de **desvio de custo** (custo previsto versus realizado por etapa) ficam condicionados à extensão de compras/estoque ou a lançamento manual de custo realizado.

**Extensões condicionais** (se a versão mínima estiver estável):

9. Compras, fornecedores e estoque (fonte do custo realizado).
10. Registro de jornada e consolidação de horas por vínculo, sem cálculo de remuneração.
11. Notificações por e-mail; composição própria; uso offline com sincronização posterior; suporte a outras UFs da SINAPI.

### 2.3 Etapas para atingir o objetivo geral (ordem cronológica)

1. Levantar requisitos funcionais e não funcionais, casos de uso e alinhar escopo com a orientação.
2. Realizar experimento técnico da SINAPI/PR (formato, volume, mês de referência) e modelar arquitetura, dados (UML/ER) e esboço de telas.
3. Implementar autenticação, cadastro de obras, pavimentos e etapas.
4. Desenvolver módulo de importação SINAPI/PR e montagem do orçamento (objetivos 1 e 3).
5. Implementar quantitativos e vínculo um item de quantitativo para várias linhas de orçamento (objetivos 2 e 4).
6. Desenvolver plano de etapas, cronograma gráfico e indicadores de prazo (objetivos 5 e 8).
7. Implementar apontamento no canteiro e portal do cliente (objetivos 6 e 7).
8. Implementar extensões condicionais, se houver margem no cronograma (objetivos 9 a 11).
9. **Validar o sistema:** testes automatizados; estudo de caso com obra fictícia no Eberick; checagem opcional com planilha real; testes de usabilidade (6 a 10 participantes, preferencialmente com perfil de canteiro); revisão de conformidade com a Lei Geral de Proteção de Dados Pessoais (LGPD).

---

## 3. JUSTIFICATIVA

O objeto do trabalho é um **sistema web de código aberto** para orçamentação e acompanhamento de obras de pequeno e médio porte, conforme detalhado no escopo (seção 5). O núcleo une quantitativos, orçamento (**SINAPI/PR** e cotações de terceiros), plano de etapas com datas previstas, apontamento no canteiro e portal ao cliente.

A forma de resolução combina **desenvolvimento iterativo**, **experimento técnico precoce da SINAPI/PR** (validação de formato e importação antes da implementação), modelagem de domínio (separação quantitativo/orçamento; um item de quantitativo para várias linhas) e arquitetura web em camadas (**React, Spring Boot, PostgreSQL**). A integração com software de projeto ocorre por arquivos exportados (Eberick ou planilha). O escopo regional limita-se ao **Paraná**, alinhado ao contexto da UTFPR e reduzindo a complexidade da importação. O backend em **Java** alinha-se à formação do curso de ADS (sem disciplina de Python). O código será publicado sob licença MIT, sem redistribuir a planilha SINAPI completa.

Justifica-se pela **fragmentação informacional** entre planilhas, mensagens informais e sistemas empresariais de custo elevado. Plataformas como o Sienge cobrem gestão ampla, porém com barreiras de adesão a obras pequenas e a um artefato acadêmico aberto; ferramentas como o OrçaFascio concentram-se na precificação e, em geral, não integram canteiro e portal ao cliente no mesmo produto. A lacuna não é a falta de software de orçamento, e sim a de um **artefato integrado, didático e de código aberto**. O trabalho dá continuidade ao TFG (SANTOS, 2022) e aplica conhecimentos do curso de Análise e Desenvolvimento de Sistemas. O apontamento pensado para celular inclui o mestre de obras (inclusão digital), sem deslocar o foco para folha de pagamento.

A **avaliação** combina estudo de caso com **obra fictícia** modelada no Eberick (reprodutível e com cenários que exercitam o vínculo um-para-várias e indicadores de prazo), checagem opcional com planilha real de colega, testes de usabilidade (6 a 10 participantes, preferencialmente incluindo perfil de canteiro) e testes automatizados. Haverá autenticação por perfil e tratamento de dados conforme a Lei Geral de Proteção de Dados Pessoais (LGPD) (BRASIL, 2018).

---

## 4. MATERIAIS

**Quadro 1 – Lista de ferramentas e tecnologias**

| Ferramenta / Tecnologia | Versão (prevista) | Finalidade |
| --- | --- | --- |
| Java | 21 LTS (ou 17+) | Linguagem do servidor |
| Spring Boot | 3.x | Framework da API REST e injeção de dependências |
| Spring Data JPA / Hibernate | estável | Persistência e acesso ao PostgreSQL |
| Spring Security | estável | Autenticação e autorização por perfil |
| Apache POI (ou equivalente) | estável | Leitura/importação da planilha SINAPI |
| PostgreSQL | 16+ | Banco de dados |
| Maven ou Gradle | estável | Build e dependências do backend |
| React / TypeScript / Vite | 18+ / 5+ / 5+ | Interface web adaptável a celular e computador |
| Node.js | 20 LTS+ | Ferramentas de montagem da interface |
| Git / GitHub | — | Controle de versões; repositório público (MIT) |
| Cursor IDE + IAG | atual | Ambiente de desenvolvimento e apoio à concepção/redação (revisado pelo autor) |
| Draw.io | web/desktop | Diagramas de requisitos, dados e arquitetura |
| Figma (ou equivalente) | web | Esboço de telas |
| JUnit / Spring Boot Test / Vitest | estável | Testes automatizados (backend e frontend) |
| Docker | estável | Implantação do estudo de caso e demonstração na defesa |
| AltoQi Eberick | licença do autor | Modelagem estrutural e quantitativos da obra fictícia (estudo de caso) |
| Planilha SINAPI/PR (Caixa/IBGE) | Paraná; mês fixo | Base oficial de custos do PR (importação local; sem redistribuição no Git) |

Fonte: Autoria própria (2026).

---

## 5. ESCOPO

O sistema destina-se a **obras de pequeno e médio porte** e a **engenheiros autônomos** — não a grandes construtoras. O acesso (engenheiro, mestre de obras, cliente e administrador) ocorre por **aplicação web adaptável** a computador, celular ou tablet, sem aplicativo instalável específico para celular.

**Versão mínima (nesta ordem):** obras, pavimentos, etapas e itens; importação **SINAPI/PR** com mês fixo; **orçamento total** da obra (SINAPI + cotação de terceiros + BDI simplificado); vínculo de **um item de quantitativo a várias linhas** de orçamento; plano de etapas com datas previstas e cronograma gráfico simples; **apontamento de avanço físico** no canteiro (não inclui gestão completa de estoque ou mão de obra); **portal do cliente** somente leitura (avanço por etapa, cronograma simplificado, curva planejado versus realizado); indicadores de **prazo** na versão mínima. **Acompanhamento físico × financeiro:** o engenheiro registra, por exemplo, que 30% da estrutura foi concluída; o sistema atualiza o avanço físico e projeta o **custo previsto** proporcional ao orçamento; o **custo realizado** da etapa exige extensão de compras ou lançamento manual.

**Extensões condicionais:** compras e estoque (e, com isso, indicadores de desvio de custo); horas por vínculo sem cálculo de remuneração; e-mail; composição própria; uso offline com sincronização posterior.

**Fora do escopo:** consulta SINAPI de outras unidades da Federação ou troca de UF no sistema; aplicativo nativo para celular; plugin de modelagem em ferramentas BIM; integração oficial com eSocial ou SPED; sensores e internet das coisas; cálculo automático de remuneração; sistema empresarial completo de gestão; redistribuição da base SINAPI completa sob licença MIT.

Conceitualmente, um item de quantitativo (ex.: 142 m² de parede) pode gerar várias linhas de orçamento (alvenaria, reboco, pintura); conversões de unidade exigem fator explícito informado pelo engenheiro.

---

## 6. CRONOGRAMA

Período: **agosto/2026 a julho/2027**. A monografia é escrita ao longo do projeto. “X” marca o mês de execução. O experimento técnico da SINAPI/PR antecede a modelagem final e a implementação do núcleo, para reduzir risco técnico antes do desenvolvimento completo.

**Quadro 2 – Cronograma**

| Atividades | Jan | Fev | Mar | Abr | Mai | Jun | Jul | Ago | Set | Out | Nov | Dez |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Pesquisa bibliográfica e trabalhos relacionados | X | | | | | | | X | X | X | | |
| Requisitos, casos de uso e alinhamento com orientador(a) | | | | | | | | X | X | | | |
| Obra fictícia: Eberick, quantitativos e cenário (paralelo) | | | | | | | | X | X | X | X | X |
| Experimento técnico SINAPI/PR (formato, volume, mês) | | | | | | | | | X | X | | |
| Modelagem UML/ER, arquitetura e esboço de telas | | | | | | | | | X | X | X | |
| Autenticação, obras, pavimentos e etapas | | | | | | | | | | X | X | |
| Importação SINAPI/PR e orçamento (obj. 1 e 3) | X | | | | | | | | | | X | X |
| Quantitativos e vínculo 1:N (obj. 2 e 4) | X | X | | | | | | | | | | X |
| Plano de etapas, Gantt e indicadores de prazo (obj. 5 e 8) | X | X | | | | | | | | | | |
| Apontamento de avanço mobile (obj. 6) | | X | X | | | | | | | | | |
| Portal do cliente (obj. 7) | | | X | X | | | | | | | | |
| Extensões condicionais (compras, horas, offline) | | | | X | X | | | | | | | |
| Testes automatizados ao longo do desenvolvimento | X | X | X | X | X | X | | | | X | X | X |
| Avaliação (obra fictícia, usabilidade) | | | | | X | X | | | | | | |
| Redação da monografia (contínua) | X | X | X | X | X | X | X | X | X | X | X | X |
| Revisão final, defesa e entrega | | | | | | | X | | | | | |

Fonte: Autoria própria (2026).

---

## REFERÊNCIAS

ANTUNES, Ricardo. **Uberização, trabalho digital e indústria 4.0**. São Paulo: Boitempo, 2020.

BIM FÓRUM BRASIL. **Pesquisa Nacional de Maturidade Digital para Incorporadoras e Construtoras**. 2025. Disponível em: https://bimforum.org.br/noticias/pesquisa-revela-que-maturidade-digital-divide-o-setor-parte-avanca-parte-ainda-opera-sem-processos-integrados/. Acesso em: 27 ago. 2026.

BRASIL. Conselho Nacional de Desenvolvimento Científico e Tecnológico. Portaria nº 2.664, de 6 de março de 2026. Institui a Política de Integridade na Atividade Científica. **Diário Oficial da União**: Brasília, DF, 6 mar. 2026. Disponível em: https://www.in.gov.br/web/dou/-/portaria-cnpq-n-2.664-de-6-de-marco-de-2026-691779232. Acesso em: 27 ago. 2026.

BRASIL. Lei nº 13.709, de 14 de agosto de 2018. Dispõe sobre a proteção de dados pessoais e altera a Lei nº 12.965, de 23 de abril de 2014 (Marco Civil da Internet). **Diário Oficial da União**: Brasília, DF, 15 ago. 2018. Seção 1.

CAIXA ECONÔMICA FEDERAL. **SINAPI: sistema nacional de pesquisa de custos e índices da construção civil**. Brasília: Caixa, [2026]. Atualização mensal. Disponível em: https://www.caixa.gov.br. Acesso em: 27 ago. 2026.

HALLWARD-DRIEMEIER, Mary; NAYYAR, Gaurav. **Trouble in the Making? The future of manufacturing-led development**. Washington, DC: World Bank, 2018.

McKINSEY & COMPANY. **Delivering on construction productivity is no longer optional**. 2024. Disponível em: https://www.mckinsey.com/capabilities/operations/our-insights/delivering-on-construction-productivity-is-no-longer-optional. Acesso em: 27 ago. 2026.

McKINSEY & COMPANY. **From start-up to scale-up: accelerating growth in construction technology**. 2023. Disponível em: https://www.mckinsey.com/industries/private-capital/our-insights/from-start-up-to-scale-up-accelerating-growth-in-construction-technology. Acesso em: 27 ago. 2026.

McKINSEY & COMPANY. **How AI is reshaping the future of the AEC industry**. 2026. Disponível em: https://www.mckinsey.com/industries/engineering-construction-and-building-materials/our-insights/how-ai-is-reshaping-the-future-of-the-aec-industry. Acesso em: 27 ago. 2026.

McKINSEY GLOBAL INSTITUTE. **Imagining construction’s digital future**. [S. l.]: McKinsey & Company, 2016.

OLIVEIRA, Daniel do Nascimento; PISSOLATO FILHO, Márcio Lúcio. **Dashboard para tomada de decisões com base em indicadores de engenharia de custos**. 2023. Trabalho de Conclusão de Curso (Bacharelado em Engenharia Civil) — Universidade Tecnológica Federal do Paraná, Curitiba, 2023. Disponível em: http://repositorio.utfpr.edu.br/jspui/handle/1/35023. Acesso em: 27 ago. 2026.

SANTOS, Matheus Cardoso Pereira. **A Revolução Industrial 4.0: a subestimação da importância das TICs pela engenharia civil como fonte de improdutividade**. 2022. Trabalho de Conclusão de Curso (Graduação em Engenharia Civil) — Centro Universitário Mater Dei, Pato Branco, 2022.
