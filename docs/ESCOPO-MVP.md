# Escopo da versão mínima (MVP) — fechado

Documento de referência para o TCC I. Consolida o que deve ser **entregue e avaliado**.  
Extensões existem como backlog opcional e **não** entram nos objetivos obrigatórios.

## Público-alvo

- Obras de **pequeno e médio porte**  
- **Engenheiros autônomos** e pequenas equipes  
- **Não** voltado a grandes construtoras / ERP corporativo completo  

## Papéis de usuário

| Papel | Capacidade no MVP |
|---|---|
| Engenheiro / administrador | Cadastro, orçamento, quantitativos, plano de etapas, indicadores |
| Mestre de obras | Apontamento de avanço físico (interface mobile-friendly) |
| Cliente | Portal somente leitura (avanço, cronograma, planejado × realizado) |

## Dentro do MVP (entrega obrigatória)

1. Cadastro de **obras, pavimentos, etapas e itens**  
2. Importação e consulta da **SINAPI/PR** com **mês de referência fixo**  
3. Montagem do **orçamento total** da obra: linhas SINAPI + cotação de terceiros + **BDI** simplificado  
4. Quantitativos de projeto (importação/cadastro; Eberick ou planilha como fonte de dados do estudo de caso)  
5. Vínculo **1:N** quantitativo → linhas de orçamento (conversão de unidade explícita)  
6. Plano de etapas com **datas previstas** + cronograma gráfico simples  
7. Apontamento de **avanço físico** no canteiro (% feito, restante, última atividade)  
8. Portal do cliente (somente leitura)  
9. Indicadores de **desvio de prazo** (planejado × realizado)  
10. Autenticação por perfil e cuidados de **LGPD**  
11. Avaliação: estudo de caso (obra fictícia), testes de usabilidade, testes automatizados das regras críticas  

### Acompanhamento físico × financeiro (regra clara)

- Registro de avanço físico (ex.: 30% da estrutura) → atualiza avanço e projeta **custo previsto** proporcional ao orçamento.  
- **Custo realizado** por etapa **não** é obrigatório no MVP (exige compras/estoque ou lançamento manual — extensão).

## Extensões condicionais (backlog — fora dos objetivos)

Só se o MVP estiver estável e houver margem de tempo:

- Compras, fornecedores e estoque (habilita desvio de custo com custo realizado)  
- Horas por vínculo **sem** cálculo de remuneração  
- Notificações por e-mail  
- Composição própria  
- Uso offline com sincronização  
- Suporte a outras UFs da SINAPI  

## Fora do escopo

- Aplicativo nativo (iOS/Android)  
- Plugin BIM / modelagem integrada  
- Integração eSocial / SPED  
- Sensores / IoT  
- Cálculo automático de remuneração / folha  
- Sistema empresarial completo de gestão  
- Redistribuição da base SINAPI completa no repositório MIT  
- Consulta SINAPI de outras UFs ou troca de UF no sistema (MVP)  

## Stack prevista (implementação — não colocar nos objetivos)

- Backend: **Java, Spring Boot, Spring Data JPA, PostgreSQL**  
- Frontend: React / TypeScript / Vite (responsivo)  
- Importação SINAPI: Apache POI (ou equivalente) para planilhas  
- Testes: JUnit / Spring Boot Test (backend); Vitest (frontend)  
- Docker para demonstração  
- Licença MIT  

**Justificativa da stack:** o currículo de ADS na UTFPR não inclui Python; Java/Spring alinha-se à formação do curso e à defesa do TCC.  

## Critério de sucesso (avaliação)

- Estudo de caso com obra fictícia (Eberick), com cenário esperado registrado previamente  
- Checagem opcional com planilha real de colega  
- Usabilidade com 6–10 participantes (preferir incluir perfil de canteiro)  
- Testes automatizados das regras críticas  
