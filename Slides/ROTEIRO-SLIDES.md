# Roteiro dos slides — defesa do TCC I

Sistema web de orçamentação e acompanhamento de obras na construção civil com base SINAPI e integração de quantitativos de projeto

**Autor:** Matheus Cardoso Pereira Santos
**Orientadora:** Profª. Drª. Soelaine Rodrigues Ascari
**Curso:** Análise e Desenvolvimento de Sistemas — DAINF — UTFPR Pato Branco

## Estrutura da apresentação

Segue a ordem do roteiro definido para a banca:

1. **Introdução** — contexto e problema
2. **Objetivos** — 2.1 Objetivo geral, 2.2 Objetivos específicos
3. **Justificativa** — relevância
4. **Referencial Teórico**
5. **Materiais e Método**
6. **Desenvolvimento**
7. **Conclusão**

> **Atenção:** a monografia entregue tem quatro capítulos (Introdução, Referencial Teórico, Materiais e Método, Desenvolvimento) e **não tem capítulo de conclusão** — o `cap-conclusoes` está comentado no `main.tex`. Para a defesa, o fecho deve ser **Considerações finais e próximos passos**, e não "resultados" nem "conclusões" no sentido de achados. Ver o bloco 7.

---

## Regras gerais

- O **título do slide é a mensagem**, não um rótulo.
- No máximo **quatro itens** por slide. Se passar, são dois slides.
- **Não ler os bullets.** Um item por vez, na sua própria fala.
- **Fonte obrigatória** em todo slide com dado ou figura, **no padrão ABNT NBR 10520:2023**: sobrenome em maiúsculas e minúsculas (sigla institucional fica em maiúsculas, como IBGE e CONFEA), ano entre parênteses. A caixa alta só aparece na lista de referências (NBR 6023), não nas chamadas.
  - **Tabela, quadro, figura ou diagrama:** linha "Fonte:" logo abaixo. Exemplos: `Fonte: Adaptado de Agarwal; Chandrasekaran; Sridhar (2016).` / `Fonte: Elaborado pelo autor com base em Autodesk (2026).` / `Fonte: Autoria própria (2026).`
  - **Frase ou bullet com dado:** citação no próprio texto, sem "Fonte:". Exemplo: `... que trabalha por conta própria (CONFEA, 2025; SENGE-RJ, 2025)`.
- **Nada de resultados.** Verbo no futuro ou como proposta: "permitirá acompanhar", "a avaliação verificará".
- Os protótipos são **especificação**, não resultado.

---

# Bloco 1 — Introdução

## Slide 1 — Capa

- Título do trabalho
- Nome do autor
- Orientadora: Profª. Drª. Soelaine Rodrigues Ascari
- Análise e Desenvolvimento de Sistemas — DAINF
- UTFPR Campus Pato Branco — novembro de 2026

**Fala (30 s):** apresentar-se e dizer o título em uma frase.

---

## Slide 2 — Roteiro

- Introdução
- Objetivos
- Justificativa
- Referencial Teórico
- Materiais e Método
- Desenvolvimento
- Conclusão

**Fala:** 15 segundos. Primeiro slide a cortar se o tempo apertar.

---

## Slide 3 — Construção: um dos setores menos digitalizados

- Figura: índice de digitalização de setores selecionados (McKinsey)
- Destaque: linha da construção; resto esmaecido (`prototipos/diagramas/indice-construcao.png`)
- À frente apenas da agricultura
- Vermelho em 7 de 10 indicadores, inclusive no **6, processos de negócio**, que corresponde ao uso de sistemas na gestão

Fonte: Adaptado de Agarwal; Chandrasekaran; Sridhar (2016). Diagnóstico reafirmado por Blanco et al. (2023).

**Fala:** "Verde é mais digitalizado, vermelho é menos. A construção está no vermelho em quase tudo e só não é a última porque a agricultura está ali embaixo."

**Fecho que valida a fonte antiga:** "O índice é de 2016, sobre a economia americana, então poderiam perguntar se envelheceu. Não envelheceu: relatórios recentes do próprio setor mantêm o diagnóstico, e a coluna 6 é a que mais interessa aqui, porque é o uso de sistemas na gestão — exatamente a camada que este trabalho ataca."

> A coluna 1 (digitalização geral) é a combinação de 27 métricas: 8 de ativos, 11 de uso e 8 de trabalho, conforme a nota de rodapé da figura.

---

## Slide 4 — E isso custa produtividade

Dois números grandes, sem figura:

| Produtividade 2000–2022 | Taxa |
|---|---|
| Construção | **+10%** |
| Manufatura | **+90%** |

Fonte: Ahmoye; Sjödin; Blanco (2026).

**Fala:** "No mesmo período em que a manufatura quase dobrou de produtividade, a construção cresceu um décimo."

---

## Slide 5 — No Brasil: um setor grande feito de empresas pequenas

**Cabeçalho do slide:**

```
1. Introdução
No Brasil: um setor grande feito de empresas pequenas
```

**Na tela, um quadro de duas colunas:**

| Um setor grande | Feito de empresas pequenas |
|---|---|
| **R$ 359,5 bilhões** de PIB em 2024 | **568 mil** empresas de construção |
| **2,9 milhões** de trabalhadores com carteira assinada | **85,2%** com até quatro pessoas |

Fonte: Elaborado pelo autor com base em CBIC (2025) e IBGE (2024).

**Fala (30 s):** "No Brasil, a construção é um setor grande: gerou 359 bilhões e meio de reais em 2024 e emprega quase três milhões de pessoas com carteira assinada. Mas esse setor grande é feito de empresas pequenas. São 568 mil empresas, e 85% delas têm no máximo quatro pessoas. É nesse escritório pequeno, que não tem departamento de tecnologia nem orçamento para licença, que o problema da gestão aparece."

> **De onde vêm os números:** o PIB e os trabalhadores formais vêm da CBIC (2025), que publica os dados do IBGE. A monografia usa o PIB no quadro de indicadores da introdução; os 2,9 milhões estão na mesma publicação. As 568 mil empresas (568.359) e os 85,2% vêm do Cadastro Central de Empresas do IBGE de 2024, a mesma tabela que a monografia cita.
>
> **Por que saíram os números antigos:** os 7,7 milhões de ocupados, os "dois em cada três informais" e a queda de 7,0% para 3,6% do valor adicionado não estão na monografia nem em nenhuma referência dela. Estavam creditados ao BIM Fórum Brasil, que não traz esses dados.
>
> **Repetição com o slide 11:** os 85,2% voltam lá, para dizer a quem o sistema serve. Aqui o número caracteriza o setor; lá, define o público. Se quiser evitar a repetição, no slide 11 diga só "o escritório pequeno que vimos na introdução".
>
> **Se perguntarem pelos informais:** os 2,9 milhões são só os formais. O setor ocupa bem mais gente fora da carteira, mas esse número não está na monografia, então não o afirme com valor exato.

---

## Slide 6 — O que os profissionais relatam na prática

- **9 em 10** relatam obras que estouram prazo ou custo
- **70%** atribuem os atrasos a falhas de processo, não a fatores externos
- **52,9%** trocam dados por arquivos, contra **27,2%** que usam plataforma de gestão compartilhada

Fonte: BIM Fórum Brasil (2024).

> **Por que três cards:** o dado do BIM (20,6% das empresas, FGV IBRE) é de adoção, não relato de profissional, e era a única menção a BIM na apresentação. Saiu do slide, e com ele a referência Castelo et al. (2024).

**Fala:** "O problema não é externo, é de gestão — e gestão dá para melhorar."

---

## Slide 7 — A proposta

- **Código aberto**, sem custo de licença
- Base pública **SINAPI**, referência do Paraná
- O diferencial: **quantitativo, orçamento e acompanhamento no mesmo vínculo**
- **Três visões** sobre a mesma base de dados: engenheiro, canteiro e cliente

**Recurso visual:** o quadro dos módulos (`prototipos/diagramas/quadro-modulos.png`, fora do Overleaf).

**Fala:** "Um sistema aberto que mantém ligados o quantitativo, o orçamento e o acompanhamento. Por isso o código é aberto, por isso a base é a SINAPI, e por isso são três visões sobre a mesma base."

> Este slide é a ponte entre o problema e os objetivos. A justificativa detalhada do custo entra no bloco 3.

---

# Bloco 2 — Objetivos

## Slide 8 — 2.1 Objetivo geral

**Na tela, apenas a frase sem os elementos, em corpo grande:**

> ## Desenvolver **e avaliar** uma versão mínima viável de sistema web de código aberto para orçamentação e acompanhamento de obras

**Fala (40 s):** "O objetivo deste trabalho é desenvolver **e avaliar** uma versão mínima viável de sistema web de código aberto para orçamentação e acompanhamento de obras, integrando base oficial de custos, quantitativos de projeto, plano de etapas, apontamento de avanço e portal do cliente. Neste TCC I eu chego até a especificação; a avaliação é o objeto do TCC II."

> **Por que sem os itens:** os quatro elementos já aparecem no slide 7 e voltam nos protótipos. Repeti-los aqui só gasta o slide. A lista fica na fala, não na tela.
>
> **O que sustenta o slide:** o destaque em "e avaliar", que separa a especificação (TCC I) da avaliação (TCC II).

### Texto integral, para consulta (não vai ao slide)

> Desenvolver e avaliar uma versão mínima viável de sistema web de código aberto para orçamentação e acompanhamento de obras na construção civil, integrando base oficial de custos, quantitativos de projeto, plano de etapas com datas previstas, apontamento de avanço e portal transparente ao cliente.

---

## Slide 9 — 2.2 Objetivos específicos

**Na tela, cinco verbos, um por linha:**

- **Especificar** — requisitos, arquitetura, modelo de dados e interfaces
- **Orçar** — com preços da SINAPI e de cotações
- **Vincular** — o quantitativo ao orçamento, com propagação das correções
- **Acompanhar** — plano de etapas, indicadores e apontamento no canteiro
- **Validar** — testes, estudo de caso e usabilidade

**Fala (40 s):** percorrer os cinco verbos, dizendo que eles seguem a ordem de construção do sistema. Os oito objetivos da monografia estão agrupados nestes cinco.

> **Por que o Orçar ficou curto:** "base oficial" é a própria SINAPI, já citada no slide 7, e o BDI é detalhe de cálculo do preço final, que aparece no protótipo do orçamento. Se perguntarem, o orçamento soma o custo direto e aplica o BDI (Benefícios e Despesas Indiretas) para chegar ao preço de venda.

> **Por que verbos:** a tela mostra a sequência do trabalho, e a fala desenvolve cada um. Cinco linhas de três palavras se leem em cinco segundos; cinco linhas de doze palavras não se leem.
>
> **Se a banca pedir os objetivos específicos completos,** eles estão na Seção 1.2.2 da monografia, em oito itens.

### Texto integral, para consulta (não vai ao slide)

1. Levantar requisitos funcionais e não funcionais do sistema
2. Projetar a arquitetura, o modelo de dados e as interfaces
3. Implementar o módulo de orçamentação
4. Implementar o módulo de quantitativos e o vínculo com o orçamento
5. Implementar o plano de etapas, o cronograma gráfico e os indicadores de desvio
6. Implementar o apontamento no canteiro e o portal do cliente
7. Validar com testes automatizados, estudo de caso e testes de usabilidade
8. Analisar e documentar os resultados, publicando o código em repositório aberto

---

# Bloco 3 — Justificativa

## Slide 10 — A barreira não é cultural, é econômica

**Cabeçalho do slide:**

```
JUSTIFICATIVA                              ← marcador de seção, 12 pt, cinza
A barreira não é cultural, é econômica     ← título, 28–32 pt
```

**Abaixo, três blocos curtos, sem menção a BIM:**

| Indicador | O que mostra |
|---|---|
| **77,1%** | veem a tecnologia de forma positiva |
| **43,1%** | apontam o preço da licença como a maior barreira |
| **3,44 meses** | de renda de um engenheiro em início de carreira, por ano de licença |

Fonte: BIM Fórum Brasil (2024); CONFEA (2025).

**Fala (45 s):** "A tecnologia não é rejeitada: 77% dos profissionais a veem de forma positiva. O que impede é o preço. A barreira mais citada, com 43%, é justamente a licença, e reunir as ferramentas de projeto e de gestão custa o equivalente a 3,44 meses de renda de um engenheiro em início de carreira, por ano. Não falta disposição: falta acesso."

> **Por que sai o BIM da tela:** este slide é sobre custo de acesso, não sobre BIM. O dado de 43,1% vem de uma pesquisa sobre adoção do BIM, mas o que ele mede é a barreira financeira, e isso vale para qualquer tecnologia do setor.
>
> **Se perguntarem de onde vem o 43,1%:** da pesquisa do BIM Fórum Brasil (2024), que perguntou aos profissionais qual era a maior barreira para adotar BIM, e o custo da licença liderou. Você pode dizer que o número foi medido no contexto do BIM, e que é o único levantamento do setor que isola a barreira financeira das demais.
>
> **O 85,2%** (empresas com até 4 pessoas) saiu da tela para desafogar. Ele volta no slide 11, ligado ao público-alvo.
>
> **O 3,44 meses** vem do quadro de licenças da monografia: R$ 27.849,00 por ano, divididos pela renda de referência de cinco salários mínimos (R$ 8.105,00).

---

## Slide 11 — Relevância

**Cabeçalho do slide:**

```
JUSTIFICATIVA        ← marcador de seção
Para quem isso importa
```

**Na tela, três públicos, um por linha:**

| Público | O que muda para ele |
|---|---|
| **Engenheiro autônomo e pequenas equipes** | 85,2% das empresas do setor têm até 4 pessoas |
| **Mestre de obras** | passa a registrar o avanço no celular, no próprio canteiro |
| **Cliente** | passa a ver o andamento da obra que paga |

Fonte: Elaborado pelo autor com base em IBGE (2024), BIM Fórum Brasil (2024) e Santos (2022).

**Fala (40 s):** "São três públicos. O engenheiro autônomo e as pequenas equipes, que hoje não têm acesso a essas ferramentas: 85,2% das empresas do setor têm até quatro pessoas. O mestre de obras, que quase nunca aparece nas pesquisas nem no software do setor. E o cliente, que passa a ver o andamento da obra que está pagando. Além disso, o código fica aberto, o que permite reuso, auditoria e continuidade da pesquisa."

> **O que saiu da tela:** o item sobre o código aberto e o sobre continuidade da pesquisa. O primeiro já está no slide 7; o segundo é argumento acadêmico, melhor falado do que lido. Ambos continuam na fala.
>
> **Por que três linhas:** a tabela transforma cinco frases em três públicos com um dado cada. A banca vê para quem o trabalho serve, e não uma lista de intenções.
>
> **O 85,2%** veio do slide 10, onde foi cortado. Fonte: IBGE (2024), Cadastro Central de Empresas.

---

# Bloco 4 — Referencial Teórico

> A detalhar. Sugestão de três slides, com os eixos do capítulo.

## Slide 12 — A obra como circuito de retroalimentação

**Cabeçalho do slide:**

```
REFERENCIAL TEÓRICO        ← marcador de seção, cinza
Medir, comparar, decidir
```

**Linha curta acima do diagrama (credita o conceito na tela):**

> Circuito de retroalimentação aplicado à obra (Dyer-Witheford, 2015)

**Diagrama (figura `prototipos/diagramas/ciclo-retroalimentacao.png`, fundo transparente):**

```
Aponta  →  Mede  →  Compara  →  Decide
   ↑                               │
   └───────────────────────────────┘
```

Fonte: Autoria própria (2026).

**Frase única abaixo do diagrama (credita Pinto na tela):**

> Delegar o processo não é substituir o engenheiro (Pinto, 2005), é otimizar o trabalho dele

**Fala (35 s):** "A cibernética chamou isso de retroalimentação: um sistema que mede e corrige a própria performance. Na obra, o ciclo é apontar o que foi executado, medir o avanço, comparar com o previsto e decidir. Se está dentro do previsto, a obra segue. Se há desvio, o engenheiro corrige o plano ou o custo. E o próximo apontamento mostra se a decisão funcionou. Hoje esse ciclo não fecha, porque os dados estão em planilhas dispersas. E há um limite: o cálculo pode ir para a máquina, mas a decisão continua com o engenheiro."

> **Por que o diagrama, e não bullets:** o conteúdo é um ciclo, e um ciclo se mostra desenhado. Quatro caixas e uma seta de retorno valem mais que quatro frases.
>
> **Por que duas atribuições:** as quatro etapas são proposta do autor, por isso o diagrama leva "Autoria própria (2026)". Os conceitos vêm dos autores e ficam creditados nas linhas de texto, em citação indireta: o circuito de retroalimentação (Dyer-Witheford, 2015, p. 69) e a delegação sem substituição (Pinto, 2005, p. 442). Assim a fala não precisa citar nomes.

---

## Slide 13 — Quanto custa digitalizar

**Cabeçalho do slide:**

```
REFERENCIAL TEÓRICO
Quanto custa digitalizar uma obra
```

**Na tela, três linhas com valores à direita, alinhados, como um extrato:**

| Camada                         | Licença por ano |
| ------------------------------ | --------------- |
| Projeto (três ferramentas)     | **R$ 24.552**   |
| Gestão, menor preço do mercado | **R$ 3.297**    |
| Gestão com o sistema proposto  | **R$ 0 (\*)**   |

Fonte: Elaborado pelo autor com base em Autodesk (2026), AltoQi (2026) e PF (2026).

(\*) Sem custo de licença. Hospedagem, suporte e treinamento, se contratados, ficam à parte

**Abaixo, uma linha só, em destaque, com a fonte logo embaixo:**

> Projeto + gestão: R$ 27.849 por ano, **3,44 meses** da renda de um engenheiro em início de carreira que trabalha por conta própria (CONFEA, 2025; SENGE-RJ, 2025; Brasil, 2025)

**Fala (35 s):** "Reunir as ferramentas de projeto custa R$ 24.552 por ano. Somando a gestão mais barata do mercado, chega a R$ 27.849, três meses e meio da renda de um engenheiro em início de carreira. Como o projeto é indispensável para entregar o serviço, é a gestão que acaba sendo cortada, e a obra volta para a planilha. É essa camada que o sistema proposto zera: não há licença. Hospedagem e suporte podem ter custo, mas o código aberto permite rodar até em máquina própria."

> **Por que a gestão separada:** o sistema proposto substitui só a camada de gestão, não as ferramentas de projeto. Comparar "R$ 0" com o total de R$ 27.849 sugeriria que ele elimina tudo, e a banca pode apontar isso. A monografia faz o mesmo raciocínio: a gestão (R$ 3.297 a R$ 4.790,40 por ano) é a camada que tende a ser dispensada.
>
> **Por que o asterisco:** custo zero é de licença. Hospedagem em servidor, suporte e treinamento podem ser contratados, como em qualquer software livre. A monografia fala em "custo zero de licença" (cap. 4, quadro de licenças).

> **Por que a tabela:** três valores alinhados à direita se comparam num relance. Em bullets, o leitor precisa procurar o número no meio da frase.
>
> **O que saiu da tela:** a instrução de "reaproveitar o quadro de licenças" era nota para você, não conteúdo. O detalhamento completo do quadro fica na reserva C.
>
> **Sobre as fontes:** o preço da OrçaFascio vem do Termo de Referência da Polícia Federal, por isso a chamada é PF (2026), não OrçaFascio. Mais Controle e Obra Prima saíram porque a tabela mostra só a gestão de menor preço. Na frase em destaque, CONFEA (2025) sustenta a renda de referência de cinco salários mínimos, SENGE-RJ (2025) o trabalho por conta própria (24% dos engenheiros em 2023, ante 13% em 2014) e Brasil (2025) o salário mínimo de 2026, base dos 3,44 meses.
>
> **Conferir no PDF da monografia:** se Autodesk tiver mais de uma obra de 2026 na lista de referências, a chamada sai com letra (2026a, 2026b). Copie a forma exata da fonte do quadro de licenças.

---

## Slide 14 — Usabilidade

**Cabeçalho do slide:**

```
REFERENCIAL TEÓRICO
Uma tela para cada contexto de uso
```

**Linha curta acima da tabela (o conceito):**

> Usabilidade é atingir o objetivo com eficácia, eficiência e satisfação (ISO, 2018)

**Na tela, um perfil por linha:**

| Perfil | Tela | O que guia o desenho |
|---|---|---|
| **Engenheiro** | computador | prevenir erros de lançamento |
| **Mestre de obras** | celular | botões ao alcance do polegar |
| **Cliente** | celular | linguagem sem jargão |

Fonte: Elaborado pelo autor com base em Nielsen (1994) e Hoober (2013).

**Fala (40 s):** "Cada perfil usa o sistema num contexto diferente. O engenheiro trabalha no computador, em sessões longas de orçamento, então a tela precisa evitar erro de lançamento. O mestre de obras usa o celular no canteiro, em pé e muitas vezes com uma mão ocupada, então os botões principais ficam embaixo, ao alcance do polegar. O cliente consulta pelo celular, sem formação técnica, então a linguagem não tem jargão. E isso vale também para o mestre, que nem sempre tem formação técnica. Na avaliação, a usabilidade será medida pelo sucesso nas tarefas, pelo tempo e pelo questionário SUS."

> **Por que voltou a ser por perfil:** mostra de uma vez qual tela cada um usa (computador ou celular). A preocupação com o mestre leigo fica na fala, sem rotular só o cliente como leigo na tela.
>
> **De onde vem cada linha:** prevenção de erros e correspondência com o mundo real (linguagem sem jargão) são heurísticas de Nielsen (1994); a zona do polegar é de Hoober (2013), em que 49% seguram e tocam o celular com uma mão só.
>
> **O que saiu:** "cor nunca sozinha" (WCAG). A ideia é que a situação de um apontamento não seja mostrada só pela cor: "Rejeitado" aparece em vermelho, mas também com ícone de alerta e com a palavra escrita, para quem não distingue cores ou lê a tela sob o sol. Mostrar isso no protótipo do apontamento, apontando a tela, é mais claro que escrever no slide.
>
> **A avaliação (sucesso, tempo, SUS ≥ 68)** fica na fala e volta no slide 19, de avaliação. Não repetir na tela.
>
> **Conferir no PDF da monografia** a forma exata da chamada da ISO, porque o `main.bib` local está vazio.

---

# Bloco 5 — Materiais e Método

> A detalhar.

## Slide 15 — Ferramentas: código aberto e aderentes ao curso

**Na tela, quatro colunas curtas:**

| Servidor | Interface | Testes | Apoio |
|---|---|---|---|
| Java | React | JUnit | Git |
| Spring Boot | TypeScript | Vitest | Docker |
| PostgreSQL | Figma | | GitHub |

Fonte: Autoria própria (2026).

**Fala (20 s):** "Todas as escolhas são de código aberto e já fazem parte da formação do curso, o que reduz o risco técnico."

> **Por que em colunas:** é uma lista de nomes, não um argumento. Em quatro colunas o olho percorre as tecnologias em segundos, e a fala diz o critério da escolha, que é o que interessa.

---

## Slide 16 — Método: Design Science Research

**Na tela, uma faixa com as seis etapas, com a divisão entre TCC I e TCC II (figura `prototipos/diagramas/dsrm-tcc1-tcc2.png`, fundo transparente):**

```
Problema → Objetivos │ Desenvolvimento → Demonstração → Avaliação → Comunicação
└──── TCC I ────┘    └──────────────── TCC II ────────────────────┘
```

Fonte: Adaptado de Jappur (2014 *apud* Freitas Junior et al., 2017).

**Fala (30 s):** "O método é a Design Science Research: a pesquisa entrega um artefato, e o artefato é o sistema. Neste TCC I eu cubro as duas primeiras etapas, identificação do problema e definição dos objetivos, e abro o projeto. O desenvolvimento, a demonstração, a avaliação e a comunicação são o TCC II."

> **Por que "Adaptado de" e "apud", e não só Freitas Junior:** as seis etapas não nasceram no artigo de Freitas Junior. A figura da DSRM é de Jappur (2014), que o artigo reproduz, e a monografia credita assim ("Adaptado de Jappur (2014) apud Junior et al. (2017)"). "Adaptado" porque o diagrama do slide é uma versão reduzida: mantém as seis etapas e acrescenta a divisão TCC I / TCC II, mas deixa de fora os pontos de início e os rótulos de conhecimento da figura original.
>
> **Correção a fazer na monografia:** a fonte da Figura "Etapas da DSRM" chama o autor de "Junior et al. (2017)", mas o sobrenome é Freitas Junior. No slide, use a forma correta. Na versão final da monografia, troque também.

> **Por que a faixa, e não bullets:** o que importa no slide é onde o TCC I termina e o TCC II começa, e isso é uma divisão no tempo, que a faixa mostra de relance.
>
> **A figura da monografia** (`figuras/metodologia/dsrm-etapas.tex`) mostra também os quatro pontos de início possíveis. Se alguém perguntar, este trabalho começou pelo problema.

---

## Slide 17 — Estudo de caso: o sobrado

**Na tela, o 3D do sobrado ao centro (`prototipos/obra/sobrado-3d.png`) e, abaixo, a frase de uma linha:**

> Térreo com garagem e serviços · superior com duas suítes

Fonte: Autoria própria (2026).

**Fala (20 s):** "A obra do estudo de caso é este sobrado de dois pavimentos, com planta e cortes já prontos: térreo com garagem, sala, cozinha e serviços, e o pavimento superior com duas suítes. Os projetos estrutural e de instalações ficam para o TCC II."

> **Por que o 3D, e não a planta:** a planta baixa não se lê de longe e ocupa muita área vertical. O 3D mostra o volume de relance e deixa o slide leve. As plantas ficam na reserva E, para o caso de alguém pedir o detalhamento.
>
> **Como foram feitas as imagens:** `prototipos/obra/sobrado-3d.png`, `prototipos/obra/sobrado-3d-diagonal.png` e `prototipos/obra/sobrado-3d-frente.png`, todas com fundo transparente, geradas por `prototipos/obra/gerar_sobrado_3d.py` a partir de `prototipos/obra/sobrado3d.html`. As dimensões vêm das pranchas em `pranchas/`: 7,00 m de largura, 9,35 m de profundidade da casa, 5,50 m de garagem, sacada de 2,87 m² e pé-direito de 2,80 m.
>
> **Se a banca perguntar as áreas:** o térreo tem garagem coberta de 38,50 m² e sala de estar e jantar de 31,51 m². O pavimento superior é recuado, com duas suítes, e sobra a laje da garagem com 21,00 m².
>
> **Se faltar tempo,** este é o primeiro slide do bloco a cortar: a fala do slide seguinte já descreve a obra.

---

## Slide 18 — Três cenários declarados antes de implementar

**Na tela, os três cenários adversos:**

| Cenário | O que testa |
|---|---|
| Cotação de esquadria atrasada | troca de preço sem perder o vínculo |
| Alvenaria de 120 para 135 m² (\*) | propagação da correção |
| Bloco vendido por milheiro | conversão de unidade |

(\*) Valores hipotéticos, definidos para forçar a propagação. O quantitativo real será extraído do projeto no TCC II

Fonte: Autoria própria (2026).

**Fala (30 s):** "A obra foi escolhida para forçar três situações difíceis, declaradas antes da implementação: uma cotação que atrasa, uma correção de quantitativo de alvenaria, aqui de 120 para 135 metros quadrados, que são valores hipotéticos, e um insumo vendido por milheiro, que exige conversão de unidade."

> **Demo na defesa:** abrir `prototipos/demo/demo-cenarios.html` e percorrer os três cards na ordem do slide. Cada card aplica o efeito no orçamento/estrutura. Serve também para os slides de vínculo e de propagação.
>
> **Por que a tabela:** cada cenário testa uma capacidade diferente do sistema, e a coluna da direita diz qual. A alvenaria e o milheiro atacam coisas distintas: propagação e conversão.
>
> **Sobre o (\*) da alvenaria:** 120 para 135 m² é só a magnitude que o cenário precisa exercitar, não o quantitativo real da obra, que sai do projeto estrutural no TCC II. Sem a nota, a banca poderia entender que esses números já são resultado de levantamento. A monografia descreve o cenário no método (correção de quantitativo de 120 para 135 m²) e usa 120 m² também como exemplo no protótipo do orçamento.
>
> **Declarados antes** é o ponto metodológico que a banca valoriza: os cenários não foram escolhidos depois de ver o resultado.

---

## Slide 19 — Avaliação em três frentes

**Na tela, três linhas:**

| Frente | Como |
|---|---|
| **Testes automatizados** | as regras críticas, a cada alteração |
| **Estudo de caso** | os três cenários, contra critérios definidos antes |
| **Usabilidade** | 3 a 5 por perfil, tarefas, SUS ≥ 68 |

Fonte: Elaborado pelo autor com base em Nielsen (2000) e Brooke (1996).

**Fala (30 s):** "A avaliação tem três frentes. Testes automatizados cobrem as regras críticas a cada alteração do código. O estudo de caso confronta os três cenários com critérios de sucesso definidos antes. E o teste de usabilidade é feito com três a cinco participantes por perfil, com tarefas por escrito e o SUS ao final, com nota de corte 68. As sessões têm termo de consentimento e os resultados são registrados por código."

> **Onde entra o TCLE:** fica na fala, não na tela. É exigência ética, não resultado, e a banca de ADS sabe que existe.

---

# Bloco 6 — Desenvolvimento

> A detalhar.

## Slide 20 — Visão geral: sete módulos, três perfis

**Cabeçalho do slide:**

```
DESENVOLVIMENTO
Sete módulos, três perfis
```

**Na tela, duas colunas apenas:**

| Módulo | Perfil |
|---|---|
| Importação SINAPI | Engenheiro |
| Estrutura da obra | Engenheiro |
| Orçamentação | Engenheiro |
| Apontamento de avanço | Canteiro |
| Aprovação de apontamentos | Engenheiro |
| Indicadores e curvas | Engenheiro |
| Portal de acompanhamento | Cliente |

Fonte: Autoria própria (2026).

**Fala (40 s):** "O sistema tem sete módulos. Três deles organizam o orçamento: a importação da base, a estrutura da obra e a orçamentação propriamente dita. Dois tratam do avanço: o mestre aponta pelo celular e o engenheiro aprova, e só o apontamento aprovado entra no cálculo. Os dois últimos leem o que foi produzido: os indicadores para o engenheiro e o portal para o cliente. A coluna de perfil mostra a divisão: cinco módulos para o engenheiro, um para o canteiro e um para o cliente. Cada perfil tem uma visão própria, e o que cada um deixa de ver é deliberado: o cliente não recebe indicadores técnicos nem as fotos do canteiro."

> **Por que duas colunas:** a terceira coluna do quadro da monografia, "capacidade essencial", repetia em palavras o que o nome do módulo já diz. Ela sai da tela e entra na fala, no detalhe de cada módulo, se houver tempo.
>
> **O que a tabela faz de melhor:** mostra em três segundos que só um módulo é do canteiro e só um é do cliente. Isso sustenta o argumento de que o sistema não é um software de engenheiro com uma tela extra.
>
> **Se a banca perguntar as capacidades:** importação SINAPI (carga da base em planilhas oficiais); estrutura da obra (hierarquia obra, pavimento, etapa e item); orçamentação (composição com SINAPI e BDI); apontamento (avanço físico do item, com foto); aprovação (validação antes do efeito no cálculo); indicadores (desempenho de prazo e de custo); portal (consulta de cronograma, orçamento e andamento).

## Slide 21 — Escopo: o que entra e o que fica fora

**Cabeçalho do slide:**

```
DESENVOLVIMENTO
O que entra na versão mínima, e o que fica fora
```

**Na tela, duas colunas lado a lado:**

| Entra | Fica fora |
|---|---|
| Base SINAPI do Paraná | Compras e estoque de materiais |
| Estrutura da obra e quantitativos | Mão de obra: apontamento e gestão de pessoal |
| Orçamento com cotação e BDI | Publicação do sistema como serviço |
| **Vínculo e propagação** | |
| Plano, apontamento e indicadores | |
| Portal do cliente | |

Fonte: Autoria própria (2026).

**Fala (35 s):** "A versão mínima reúne oito capacidades, da importação da base ao portal do cliente, com o vínculo entre quantitativo e orçamento no centro. Ficam fora três frentes. Compras e estoque de materiais, que é logística de suprimento. Mão de obra, tanto o apontamento quanto a gestão de pessoal do canteiro. E publicar o sistema como serviço: a entrega é o código aberto e o ambiente de demonstração. O que sai não enfraquece o trabalho, porque nenhuma dessas frentes toca o ciclo medir, comparar e decidir."

> **Por que a coluna do "fora":** o escopo só convence quando mostra o que deixou de fora. A banca costuma perguntar exatamente isso, e a resposta está na tela.
>
> **O que está em negrito:** o vínculo e a propagação, que são o diferencial. Todo o resto existe para sustentar essa ligação.
>
> **Sobre o RH do canteiro:** é fronteira delicada e vale explicar antes que alguém pergunte. O sistema registra o que foi executado, com data e autor, mas não controla ponto, jornada, produtividade individual nem folha de pagamento. A monografia justifica essa escolha no referencial: registrar o fato produzido, sem cronometrar, ranquear ou avaliar o mestre de obras. Se a banca insistir, essa é a resposta, e ela também protege o trabalho de uma crítica trabalhista.
>
> **Se perguntarem por que cortaram compras e estoque:** exigem integração com fornecedores e não afetam o vínculo entre quantitativo e orçamento; o apontamento de mão de obra mede produtividade de equipe, que é outro objeto. Ficam como extensões futuras, e a monografia as trata assim.
>
> **Sobre a publicação como serviço:** rodar em servidor definitivo, com domínio, backup, monitoramento, suporte a usuários e responsabilidade sobre dados (LGPD), não é objeto da avaliação. A entrega é a documentação, o código publicado sob licença MIT e o ambiente de demonstração em Docker.
>
> **O número 8** vem da lista de alíneas do escopo do produto: importação da base, estrutura da obra, quantitativos, orçamentação, vínculo, apontamento com aprovação, indicadores e portal. Na tela elas aparecem agrupadas em seis linhas para caber.

## Slide 22 — O vínculo: um quantitativo, várias linhas de orçamento

**Cabeçalho do slide:**

```
DESENVOLVIMENTO
Do projeto ao preço, um caminho só
```

**Na tela, o diagrama do fluxo (figura `prototipos/diagramas/fluxo-vinculo.png`, fundo transparente):**

```
Planilha ┐
Extração ├→ Validação → Alocação → Item → Unidade? → Linhas de orçamento → Custo → BDI → Preço
Extração ┘
```

Fonte: Autoria própria (2026).

**Fala (40 s):** "O sistema tem três portas de entrada, uma para cada origem de quantitativo: a planilha arquitetônica, a extração estrutural do Eberick e a de instalações do Builder. Todas passam pela mesma validação, de tipo, unidade e quantidade, e caem na mesma hierarquia, pavimento ou obra geral. Daí em diante o caminho é único: o item quantitativo, o vínculo, a linha de orçamento, o custo direto, o BDI e o preço final. Não existe rota alternativa do projeto ao preço, e é essa unicidade que permite a uma correção voltar sozinha pelo mesmo caminho. E um item alimenta várias linhas: a alvenaria gera a linha de assentamento, com composição da base, e a de fornecimento do bloco, com cotação própria e fator de conversão."

> **Demo na defesa:** em `prototipos/demo/demo-cenarios.html`, use o **cenário 1** só para vínculo/preço (a alvenaria e o fator somem da tela) e o **cenário 3** só para milheiro/conversão (a esquadria some). São a mesma página, mas cada cartão isola um assunto.
>
> **Por que o diagrama:** o slide é sobre um caminho, e caminho se mostra. A figura é a versão reduzida da Figura do fluxo do quantitativo da monografia, com o estilo dos outros slides.
>
> **Onde está o diferencial:** no losango "unidade compatível". Se a unidade da linha não bate com a do item, o sistema rejeita com aviso em vez de converter no escuro. O fator de conversão só entra quando as unidades diferem de forma conhecida, como metro quadrado para milheiro.
>
> **Se perguntarem por que três origens:** porque o projeto chega em formatos diferentes. A arquitetura vem em planilha padronizada; a estrutura e as instalações vêm de extração dos modelos do Eberick e do Builder. O sistema aceita as três e converge, em vez de exigir uma entrada única.
>
> **Não confundir com o slide seguinte:** aqui o tema é o caminho normal do quantitativo. Lá é a correção de um quantitativo já vinculado, e o tudo ou nada da transação.

## Slide 23 — A propagação: tudo ou nada

**Cabeçalho do slide:**

```
DESENVOLVIMENTO
Corrigir uma vez, atualizar tudo
```

**Na tela, o diagrama do fluxo (figura `prototipos/diagramas/fluxo-propagacao.png`, fundo transparente):**

```
Correção → [ Atualiza o item → Recalcula linhas → Recalcula custo, BDI e preço → Recalcula indicadores ]
                                                                                         ↓
                                         Confirma ← sim ← Concluída sem erros? → não → Desfaz
```

Fonte: Autoria própria (2026).

**Fala (40 s):** "E quando o projeto muda? Digamos que uma revisão aumente a área de alvenaria. O engenheiro corrige o item uma única vez, e o sistema faz o resto, sempre na mesma ordem: atualiza o item, recalcula as linhas vinculadas a ele, recalcula custo direto, BDI e preço final, e por último os indicadores e a curva. Tudo isso acontece dentro de uma transação. Se todos os passos dão certo, a correção é confirmada e o engenheiro e o cliente passam a ver os valores novos. Se qualquer passo falha, o sistema desfaz tudo, como se a correção nunca tivesse acontecido. É o requisito de integridade do sistema: a correção nunca fica pela metade, e o orçamento e os indicadores nunca contam histórias diferentes."

> **Demo na defesa:** em `prototipos/demo/demo-cenarios.html`, cenário 2 (alvenaria 120→135). Aplique a correção, alterne Estrutura ↔ Orçamento e use Desfazer para ilustrar o ramo “Desfaz: sem efeito”.
>
> **Por que tudo ou nada:** a correção toca muitas coisas ao mesmo tempo (linhas, custos, indicadores e curva). Uma atualização pela metade seria pior que nenhuma, porque deixaria o orçamento dizendo uma coisa e os indicadores outra. É a forma desenhada do requisito não funcional de integridade, o RNF04.
>
> **O quadro tracejado** é a transação. Tudo o que está dentro dele acontece junto ou não acontece. O losango é o desfecho binário.
>
> **Se perguntarem como isso é garantido:** pela transação do PostgreSQL, que preserva a validade dos dados mesmo em caso de falha. Foi um dos motivos da escolha do banco.
>
> **Se perguntarem o que o engenheiro vê:** o critério de aceitação do RF09 exige exibir o valor anterior e o novo, para que a correção seja conferível.
>
> **Linhas avulsas** (taxas, serviços gerais), lançadas sem vínculo com um item, ficam fora do alcance da propagação. Têm quantidade e preço próprios.
>
> **Ligação com o slide anterior:** a propagação só é confiável porque o vínculo recusa unidades incompatíveis e a linha nunca guarda quantidade própria. O que se corrige depois propaga sem ambiguidade porque nunca teve como divergir.

## Slide 24 — Protótipo: orçamento (engenheiro)

**Cabeçalho do slide:**

```
DESENVOLVIMENTO
O orçamento na visão do engenheiro
```

**Na tela, só o protótipo, ocupando o slide inteiro abaixo do título** (figura `overleaf/figuras/prototipos/prot-orcamento.png`).

Fonte: Autoria própria (2026).

**Fala (40 s):** "Esta é a tela de orçamento do engenheiro, já com o sobrado. O que importa está na coluna de origem: cada linha aponta para o item do projeto que gerou a quantidade. Vejam a alvenaria do térreo. O mesmo item de 120 metros quadrados alimenta duas linhas, o assentamento, com composição da SINAPI, e o fornecimento do bloco, com cotação e fator de conversão para milheiro. O cadeado indica que a quantidade vem do item e não se edita na linha. Já as instalações provisórias são lançamento direto, sem vínculo, e ficam fora da propagação. No rodapé, custo direto, BDI e preço final."

> **Onde apontar:** a fala percorre a tela de cima para baixo, na ordem coluna de origem, as duas linhas da alvenaria com o selo "2 linhas", o cadeado, a linha de lançamento direto e o rodapé. Se usar o apontador laser, siga essa ordem.
>
> **Se perguntarem pelo menu lateral:** é a árvore da estrutura da obra (obra geral, pavimentos e etapas) e funciona como filtro. As disciplinas de projeto não têm menu próprio, e as instalações aparecem como etapas da obra geral.
>
> **Se perguntarem pelos valores:** a tela é protótipo, não implementação. Os números ilustram o leiaute e as regras do vínculo.
>
> **Ligação com os slides 22 e 23:** é aqui que o caminho do vínculo e a propagação aparecem para o usuário. A nota no rodapé da tela lembra que a correção recalcula as linhas vinculadas em uma única transação.

## Slide 25 — Protótipo: indicadores (engenheiro)

**Cabeçalho do slide:**

```
DESENVOLVIMENTO
Os indicadores na visão do engenheiro
```

**Na tela, só o protótipo, ocupando o slide inteiro abaixo do título** (figura `overleaf/figuras/prototipos/prot-indicadores.png`).

Fonte: Autoria própria (2026).

**Fala (40 s):** "É aqui que o circuito de medir, comparar e decidir se fecha. A tela lê a obra em três níveis. No topo, os cartões: o índice de prazo de 0,95 diz que a obra anda 5% abaixo do ritmo planejado, e, mantido esse ritmo, o término passa de 26 de março para 15 de abril, vinte dias de atraso. O índice de custo, de 1,02, diz que cada real gasto rende um real e dois centavos de serviço. No centro, a curva compara o planejado, o executado e o gasto mês a mês, com a projeção até o fim. Na base, o avanço de cada etapa contra o previsto. E nenhum desses números é digitado: todos vêm dos apontamentos do canteiro que o engenheiro aprovou."

> **Onde apontar:** cartões de prazo e de término (em laranja), a distância entre as curvas do planejado e do agregado, a seta de "término +20 dias" e as duas etapas atrasadas na tabela.
>
> **Se perguntarem pelo método:** é o método do valor agregado, na data de status. O índice de desempenho de prazo (IDP) divide o valor agregado pelo planejado. O índice de desempenho de custo (IDC) divide o valor agregado pelo custo real. Abaixo de 1, o prazo está atrasado ou o custo, estourado.
>
> **De onde vêm os 20 dias:** a duração planejada de 389 dias, dividida pelo IDP de 0,95, dá cerca de 409 dias.
>
> **O aviso amarelo no topo:** dois apontamentos aguardam aprovação. Os indicadores só consideram os aprovados, e a aba de aprovações mostra a mesma contagem (UC13).
>
> **Se perguntarem pelos valores:** são de protótipo e ilustram a leitura da tela. O cálculo sobre dados do sobrado é parte do TCC II.

## Slide 26 — Protótipo: apontamento (canteiro)

**Cabeçalho do slide:**

```
DESENVOLVIMENTO
O apontamento na visão do mestre de obras
```

**Na tela, só o protótipo com as três telas do celular, ocupando o slide inteiro abaixo do título** (figura `overleaf/figuras/prototipos/prot-apontamento.png`).

Fonte: Autoria própria (2026).

**Fala (40 s):** "Do outro lado do circuito está o mestre de obras, no celular, em três telas. Na primeira, ele escolhe a etapa, e vê só o que já foi feito, sem prazos nem indicadores. Na segunda, informa quanto executou hoje, na unidade do próprio item, com botões grandes de mais e menos e atalhos para usar com uma mão só. A foto é opcional e serve de evidência ao engenheiro. O novo acumulado aparece, mas quem calcula é o sistema, e ele só vale depois da aprovação. Na terceira, o mestre acompanha os registros: aguardando, aprovado ou rejeitado, com o motivo e o atalho para corrigir. É esse registro aprovado que alimenta os indicadores do slide anterior."

> **Onde apontar:** o número grande de 42,00 m² com os botões de mais e menos (tela b), a frase "calculado pelo sistema, vale após a aprovação do engenheiro" (tela b) e o cartão vermelho do registro rejeitado (tela c).
>
> **A inversão (UC11):** o canteiro informa o fato que produz, e o cálculo fica com o sistema. O mestre não digita percentual, não é cronometrado, ranqueado nem avaliado.
>
> **Ligação com a usabilidade (slide 14):** celular, botões ao alcance do polegar e atalhos de ajuste rápido atendem ao RNF02. O máximo disponível no item aparece na tela, o que previne o erro antes de ele acontecer.
>
> **Se perguntarem pelo rejeitado:** o engenheiro informa o motivo, o mestre corrige e o registro volta para aprovação (RF19). Enquanto isso, ele não entra nos indicadores.
>
> **Se perguntarem pela foto:** é opcional e fica restrita ao engenheiro, como evidência para a aprovação. Não aparece para o cliente (RNF08).

## Slide 27 — Protótipo: portal (cliente)

**Cabeçalho do slide:**

```
DESENVOLVIMENTO
O acompanhamento na visão do cliente
```

**Na tela, só o protótipo com as três telas do celular, ocupando o slide inteiro abaixo do título** (figura `overleaf/figuras/prototipos/prot-portal.png`).

Fonte: Autoria própria (2026).

**Fala (40 s):** "E a terceira ponta é o cliente, também no celular e só para leitura. No início, ele vê que a obra está em 45%, quando foi atualizada e por quem. Logo abaixo, o que mudou na semana: os 42 metros quadrados que o mestre registrou aparecem como paredes do térreo levantadas. No cronograma, cada etapa está concluída, em andamento ou é a próxima, sem datas nem índices. No orçamento, o valor contratado, o que já foi executado e o que falta, etapa por etapa. São os mesmos números do engenheiro, traduzidos para quem não é do ramo."

> **Onde apontar:** o anel de 45% (tela a), a novidade "Paredes do térreo, mais 42 m² de paredes levantadas" (tela a) e o valor contratado no topo da tela c.
>
> **A tradução de nomes:** a alvenaria do engenheiro vira paredes, a superestrutura vira estrutura, os revestimentos viram acabamentos e a cobertura vira telhado. Os índices de desempenho não aparecem para o cliente.
>
> **Os números batem com os outros slides:** o valor contratado de R$ 479.997,30 é o preço final do orçamento (slide 24), e os 45% são o avanço do slide 25. O percentual e o executado vêm do avanço das etapas ponderado pelo custo de cada uma.
>
> **Se perguntarem pelo BDI:** o cliente não vê o termo. Uma nota explica que os valores incluem materiais, mão de obra, impostos e administração da construtora. Linhas, composições e cotações ficam na visão do engenheiro.
>
> **Somente leitura (RF20 e RNF03):** o selo no topo de cada tela deixa isso claro. O cliente acompanha, não altera nada.
>
> **Ligação com a usabilidade (slide 14):** é o perfil da linguagem sem jargão.

## Slide 28 — Cronograma

Quadro do cronograma: TCC I até dezembro de 2026, TCC II até junho de 2027.

---

# Bloco 7 — Conclusão

> **Cuidado:** chamar de "Conclusão" e apresentar achados seria contraditório, porque a avaliação é o objeto do TCC II. O fecho deve mostrar o que está consolidado e o que vem depois.

## Slide 29 — Considerações finais

**Cabeçalho do slide:**

```
CONSIDERAÇÕES FINAIS
Especificado agora, construído e avaliado em 2027
```

**Na tela, um quadro de duas colunas:**

| TCC I, entregue | TCC II, a seguir |
|---|---|
| Problema e justificativa com dados do setor | Implementação dos sete módulos |
| Requisitos, modelagem e fluxos críticos | Estudo de caso no sobrado com os três cenários |
| Protótipos das três visões | Testes de usabilidade com os três perfis |
| Método e critérios de avaliação definidos | Código publicado sob licença MIT |

Fonte: Autoria própria (2026).

**Fala (40 s):** "Para fechar. Neste TCC I, o problema está caracterizado com dados do setor, o sistema está especificado em requisitos, modelagem e fluxos, as três visões estão prototipadas e o método de avaliação está definido, com os critérios declarados antes. O TCC II, no primeiro semestre de 2027, transforma essa especificação em sistema: implementa os sete módulos, executa o estudo de caso no sobrado com os três cenários, testa a usabilidade com engenheiro, mestre e cliente, e publica o código aberto. A pergunta que o trabalho vai responder é se um engenheiro em início de carreira consegue medir, comparar e decidir na própria obra sem pagar licença por isso. Obrigado."

> **Por que um slide só:** os antigos slides 29 (consolidado) e 30 (próximos passos) foram unidos. As duas colunas mostram, lado a lado, a divisão que a banca precisa entender, o que foi feito e o que falta, e a apresentação ganha 40 segundos.
>
> **Por que não "Conclusão":** a monografia não tem capítulo de conclusão, e a avaliação é objeto do TCC II. Apresentar achados aqui seria contraditório. O título fala em especificado, não em resultado.
>
> **A última frase da fala** retoma o circuito do slide 12 (medir, comparar, decidir) e a barreira econômica do slide 10. É o fio da apresentação inteira em uma pergunta.
>
> **Depois do "Obrigado", deixe este slide na tela** durante a arguição. Ele resume o trabalho e ajuda a banca a formular as perguntas sobre o que vem no TCC II.
>
> **Se perguntarem pelos ajustes da banca:** entram em dezembro, junto com a preparação do ambiente de desenvolvimento, antes do primeiro bloco de implementação.

---

# Referências

## Slide 29 — Referências (dividir em dois slides, 29 e 30)

Não são apresentados. Ficam depois da conclusão, para consulta da banca. Cabeçalho `8. Referências`.

**Formato (ABNT NBR 6023:2018):** alinhamento à esquerda, espaço simples, uma linha em branco entre as referências, ordem alfabética. Título em **negrito**, subtítulo (depois dos dois-pontos) sem negrito, nada em itálico. Prenomes abreviados, como na monografia. Arial 10 (9 se não couber), oito no primeiro slide e dez no segundo.

As 18 entradas cobrem exatamente o que os slides definitivos citam. Jappur (2014) não entra, porque foi citado por *apud* e só a obra consultada vai à lista.

**Slide 29 (A a BR):**

AGARWAL, R.; CHANDRASEKARAN, S.; SRIDHAR, M. **Imagining construction's digital future**. [S. l.]: McKinsey & Company, 24 jun. 2016. Disponível em: https://www.mckinsey.com/capabilities/operations/our-insights/imagining-constructions-digital-future. Acesso em: 16 set. 2026.

AHMOYE, D.; SJÖDIN, E.; BLANCO, J. L. **How AI is reshaping the future of the AEC industry**. [S. l.]: McKinsey & Company, 15 jul. 2026. Disponível em: https://www.mckinsey.com/industries/engineering-construction-and-building-materials/our-insights/how-ai-is-reshaping-the-future-of-the-aec-industry. Acesso em: 16 set. 2026.

ALTOQI. **Planos e preços**: Eberick. Florianópolis: AltoQi, 2026. Disponível em: https://www.altoqi.com.br/planos/eberick. Acesso em: 12 nov. 2026.

AUTODESK. **AutoCAD**: visão geral e preços. San Rafael: Autodesk, 2026a. Disponível em: https://www.autodesk.com/br/products/autocad/overview. Acesso em: 12 nov. 2026.

AUTODESK. **Revit**: visão geral e preços. San Rafael: Autodesk, 2026b. Disponível em: https://www.autodesk.com/br/products/revit/overview. Acesso em: 12 nov. 2026.

BIM FÓRUM BRASIL. **Segunda Pesquisa Nacional sobre Digitalização no Âmbito da Indústria da Construção**: painel de resultados. [S. l.]: BIM Fórum Brasil, 2024. Disponível em: https://app.powerbi.com/view?r=eyJrIjoiZWNlMmI3NmUtMWRhNi00MWQ3LTg5OTAtYWU4MjMyZmEwODFiIiwidCI6IjZiYmJjNWFmLTcxZDAtNDZiNC04NGM1LTI4ODNlZjhkYWY3YiJ9. Acesso em: 16 set. 2026.

BLANCO, J. L. et al. **From start-up to scale up**: accelerating growth in construction technology. [S. l.]: McKinsey & Company, 3 maio 2023. Disponível em: https://www.mckinsey.com/industries/private-capital/our-insights/from-start-up-to-scale-up-accelerating-growth-in-construction-technology. Acesso em: 16 set. 2026.

BRASIL. Decreto nº 12.797, de 23 de dezembro de 2025. Regulamenta a Lei nº 14.663, de 28 de agosto de 2023, que dispõe sobre o valor do salário mínimo. Brasília, DF: **Presidência da República**, 2025. Disponível em: https://planalto.gov.br/ccivil_03/_ato2023-2026/2025/decreto/d12797.htm. Acesso em: 10 nov. 2026.

**Slide 30 (CB a V):**

CBIC. **Construção civil cresce 4,3% em 2024 e impulsiona economia nacional**. [S. l.]: CBIC, 7 mar. 2025. Disponível em: https://cbic.org.br/construcao-civil-cresce-43-em-2024-e-impulsiona-economia-nacional/. Acesso em: 16 set. 2026.

CONFEA. **Mini-Censo Confea**: perfil dos profissionais do Sistema Confea/Crea. Brasília: Confea, 2025. Disponível em: https://www.confea.org.br/midias/uploads-imce/Pesquisa_Quaest_Confea_0.pdf. Acesso em: 10 nov. 2026.

FREITAS JUNIOR, V. et al. Design Science Research Methodology enquanto estratégia metodológica para a pesquisa tecnológica. **Revista Espacios**, Caracas, v. 38, n. 6, p. 25, 2017. Disponível em: https://www.revistaespacios.com/a17v38n06/17380625.html. Acesso em: 18 set. 2026.

HOOBER, S. **How do users really hold mobile devices?** [S. l.]: UXmatters, 18 fev. 2013. Disponível em: https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php. Acesso em: 11 nov. 2026.

IBGE. **Tabela 9582**: empresas e outras organizações, por seção de atividade (CNAE 2.0), faixas de pessoal ocupado e ano de fundação. Rio de Janeiro: IBGE, 2024. Disponível em: https://sidra.ibge.gov.br/tabela/9582. Acesso em: 16 set. 2026.

NIELSEN, J. **10 usability heuristics for user interface design**. [S. l.]: Nielsen Norman Group, 1994. Disponível em: https://www.nngroup.com/articles/ten-usability-heuristics/. Acesso em: 11 nov. 2026.

PF. **Termo de Referência nº 10/2026**: contratação de serviço de acesso à plataforma OrçaFascio, em modelo Software as a Service (SaaS). Porto Velho: PF, 2026. Disponível em: https://www.gov.br/pf/pt-br/assuntos/licitacoes/2026/rondonia/dispensa-de-licitacao/inexigibilidade-no-13-2026-contratacao-de-servico-de-acesso-a-plataforma-orcafascio-em-modelo-software-as-a-service-saas/tr200378_000010_2026__2_.pdf. Acesso em: 10 nov. 2026.

PINTO, A. V. **O conceito de tecnologia**. Rio de Janeiro: Contraponto, 2005. v. 1.

SANTOS, M. C. P. **A Revolução Industrial 4.0**: a subestimação da importância das TICs pela engenharia civil como fonte de improdutividade. 2022. Trabalho Final de Graduação (Graduação em Engenharia Civil) – Centro Universitário Mater Dei, Pato Branco, 2022.

SENGE-RJ. **PJTização avança sobre as engenharias na última década**. Rio de Janeiro: Senge-RJ, 4 dez. 2025. Disponível em: https://sengerj.org.br/pjtizacao-avanca-sobre-as-engenharias-na-ultima-decada/. Acesso em: 10 nov. 2026.

> **Origem dos dados:** a lista de referências do PDF da monografia compilado em 11/11/2026, com a forma ajustada à NBR 6023 (entidade em caixa alta, local e editora, data completa e "Acesso em"). As datas de acesso vêm do `.bib`. Autodesk e AltoQi não têm data registrada: abra as três páginas e mantenha a data do dia em que abrir.
>
> **Letras no ano:** como a lista dos slides tem duas entradas da Autodesk de 2026, elas recebem 2026a e 2026b. A fonte do slide 13 passa a ser "Elaborado pelo autor com base em Autodesk (2026a, 2026b), AltoQi (2026) e PF (2026)".
>
> **Pinto (2005):** Álvaro Vieira Pinto entra pelo último sobrenome (PINTO, Álvaro Vieira), como no Overleaf. A chamada do slide 12, "(Pinto, 2005)", está certa.
>
> **Correções na monografia, depois da banca:** a lista compilada traz "PINTO, V." (deveria ser PINTO, A. V., com `author = {Pinto, Álvaro Vieira}` no `.bib`) e "JUNIOR, V. F. et al." (deveria ser FREITAS JUNIOR, V. et al., com o sobrenome composto entre chaves, `{Freitas Junior}, Vanderlei`). As três entradas da Autodesk e as três da AltoQi saem sem letra no ano, o que a NBR 10520 exige quando autor e ano se repetem, e nenhuma entrada mostra "Acesso em", porque o estilo não imprime o campo `urldate`.

---

# Reservas (não entram na sequência principal)

## Reserva A — AltoQi Visus

**Pergunta provável:** "Você conhece o AltoQi Visus?"

**Resposta:** "Conheço. É uma plataforma OpenBIM que faz o vínculo entre quantitativo, orçamento e planejamento, no mesmo ecossistema do Eberick e do Builder que usei no estudo de caso. A diferença é o ponto de partida. O Visus tira o máximo quando existe modelo BIM, e só 20,6% das empresas usam BIM no Brasil, com o custo da licença como barreira mais citada. O sistema proposto faz esse mesmo vínculo a partir de planilhas, sem BIM, aberto e sem licença, e acrescenta o canteiro no celular e o portal do cliente leigo.

| | AltoQi Visus | Sistema proposto |
|---|---|---|
| Entrada de dados | Modelo BIM (IFC) ou planilhas | Planilhas e extrações 2D |
| Licença | Paga, preço sob consulta | Código aberto, sem licença |
| Público | Gestores e investidores | Engenheiro autônomo e pequeno porte |
| Canteiro | Medição pela equipe técnica | Apontamento pelo mestre, no celular, com aprovação |
| Cliente | Dashboards técnicos | Portal em linguagem sem jargão |

> Versão final: incluir o Visus no quadro de licenças como "sob consulta" e uma frase no referencial.

## Reserva B — Normalização das referências

**Se perguntarem sobre formatação:** "Essa é a versão para a banca. As correções de normalização entram na versão final." Não transformar em errata formal nem em slide próprio.

## Reserva C — Licenças e renda do engenheiro

Quadro completo de custo anual de licenciamento da monografia, à mão caso a banca queira ver os valores.

## Reserva D — SINAPI e composição

**O que é**

- Base pública de custos, mantida pela CAIXA com o IBGE
- Referência em obras públicas desde o Decreto nº 7.983, de 2013
- Traz **insumos** e **composições**

**O que é uma composição**
1 m² de alvenaria de vedação com bloco cerâmico 9×19×19 cm (SINAPI 103328, ref. 09/2026, R$ 68,40)

| Componente | Unidade | Coeficiente por m² |
|---|---|---|
| Bloco cerâmico 9×19×19 cm | un | *(preencher com a planilha)* |
| Argamassa (cimento e areia) | m³ | *(preencher com a planilha)* |
| Pedreiro | h | *(preencher com a planilha)* |
| Servente | h | *(preencher com a planilha)* |

**A ligação com o trabalho**

> 120 m² de alvenaria *(quantitativo, vem do projeto)*
> × R$ 68,40 *(custo unitário, vem da composição)*
> = **R$ 8.208,00** *(linha do orçamento)*

**Fala:** "O quantitativo vem do projeto, o preço vem da base, e o sistema mantém os dois ligados. É essa alvenaria que aparece nos quatro módulos."

> Os coeficientes devem ser copiados da planilha SINAPI efetivamente usada. Não preencher de memória.

## Reserva E — Plantas e cortes do sobrado

Se pedirem o detalhamento da obra: `prototipos/obra/obra-sobrado.png` (térreo e pavimento superior) e `prototipos/obra/obra-corte-aa.png` (corte, com pé-direito de 2,80 m). As imagens vêm de `prototipos/obra/renderizar_pranchas.py`, a partir das pranchas em `pranchas/`.

---

# Pendências

- [ ] Preencher os coeficientes da composição SINAPI 103328 (Reserva D)
- [ ] Confirmar no IBGE a série de participação da construção no valor adicionado (3,6% em 2024; 7,0% em 2000)
- [ ] Confirmar os dados de informalidade da PNAD Contínua (61,3% em 2024; 7,7 milhões de ocupados)
- [ ] Baixar `main.bib` do Overleaf e restaurar a versão local (está vazia)
- [ ] Definir fonte e paleta dos slides no PowerPoint, usando o fundo `Slides/Imagem.png`
- [ ] Detalhar os blocos 4, 5 e 6 (Referencial, Materiais e Método, Desenvolvimento)
