# Objetivos — redação para o TCC I

Alinhado ao feedback da **orientadora** (etapas de desenvolvimento/validação) e do **avaliador** (sem nomes de software nos objetivos; sem extensões condicionais; lista unificada).

> A proposta PDF enviada **não** precisa ser reescrita. Use este texto na monografia (Overleaf) / TCC I.

## Objetivo geral

Desenvolver e avaliar uma versão mínima viável de sistema web de código aberto para orçamentação e acompanhamento de obras na construção civil, integrando base oficial de custos, quantitativos de projeto, plano de etapas com datas previstas, apontamento de avanço e portal transparente ao cliente.

## Objetivos específicos (etapas)

1. Realizar o levantamento de requisitos funcionais e não funcionais do sistema, considerando as necessidades de orçamentação, acompanhamento de avanço e transparência ao cliente em obras de pequeno e médio porte.  
2. Projetar a arquitetura do sistema web, o modelo de dados e as interfaces, incluindo a estrutura necessária à importação e consulta da base oficial de custos e ao vínculo entre quantitativos e linhas de orçamento.  
3. Implementar o módulo de orçamentação, permitindo a montagem do orçamento da obra a partir da base oficial de custos, de cotações de terceiros e de benefícios e despesas indiretas simplificados.  
4. Implementar o módulo de quantitativos e o vínculo de cada item de quantitativo a uma ou mais linhas de orçamento, com regras explícitas de unidade e quantidade.  
5. Implementar o plano de etapas com datas previstas, a visualização do avanço em cronograma gráfico e os indicadores de desvio de prazo (planejado versus realizado).  
6. Implementar o apontamento de avanço no canteiro por interface adaptada a dispositivos móveis e o portal de consulta ao cliente em modo somente leitura.  
7. Validar o sistema por meio de testes automatizados, estudo de caso com obra projetada para fins de teste e testes de usabilidade com usuários dos perfis previstos, observando requisitos de autenticação e proteção de dados pessoais.

## O que não entra como objetivo específico

- Compras, estoque, horas, e-mail, offline, outras UFs da SINAPI (extensões opcionais — ver `ESCOPO-MVP.md`)  
- Nomes de ferramentas (Eberick, React, Spring Boot, etc.) — esses ficam em materiais/metodologia  
- Lista longa de features soltas — o detalhamento funcional fica no capítulo de escopo / requisitos  

## Mapa rápido: etapa → capacidade do sistema

| Objetivo específico | Capacidade coberta |
|---|---|
| 1 | Requisitos / domínio |
| 2 | Arquitetura + importação da base + modelo 1:N |
| 3 | Orçamento (base oficial + terceiros + BDI) |
| 4 | Quantitativos e vínculo 1:N |
| 5 | Cronograma + indicadores de prazo |
| 6 | Apontamento canteiro + portal cliente |
| 7 | Avaliação / validação |
