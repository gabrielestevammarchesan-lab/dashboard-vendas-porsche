# Dashboard de Vendas Porsche

Dashboard interativa em **HTML, arquivo único**, que responde a três perguntas de negócio sobre 100 vendas de uma base de estudo: **o que vende, onde vende e como o cliente paga**. Tem filtros, indicadores de topo e gráficos que também funcionam como filtro.

**Dashboard publicada:** https://gabrielestevammarchesan-lab.github.io/dashboard-vendas-porsche/

Projeto do Desafio de Projeto da DIO. A dashboard é o arquivo [`index.html`](index.html).

![Dashboard completa](images/01_dashboard.png)

## As perguntas de negócio, e por quê

| # | Pergunta | Por que importa | Resposta (sem filtros) |
|---|---|---|---|
| 1 | **Quais linhas de modelo trazem mais receita, e com que ticket médio?** | Mostra onde está o dinheiro. Volume de vendas e receita não andam juntos. | O **911** lidera com **33% da receita** (23 vendas) e tem o maior ticket médio, **US$ 185.770**. O **Macan** vende quase tanto (17 vendas), mas fica com só 10% da receita. |
| 2 | **Em quais estados a receita se concentra?** | Indica onde reforçar estoque, equipe e marketing. | **TX, CA e AZ** somam **37% da receita**, entre 33 estados com vendas. |
| 3 | **Como os clientes pagam, e quanto depende de crédito?** | Financiamento e leasing dependem de juros e aprovação, então é a receita mais sensível. | **21% da receita** vem de crédito. A forma mais usada é a **transferência bancária (wire)**, com 26 vendas. |

**Indicadores de topo:** receita (US$ 12,83 milhões), vendas (100), ticket médio (US$ 128 mil), **% da receita já entregue (40%)** e **vendas canceladas (7, US$ 625 mil)**.

**Filtros:** linha, estado, ano-modelo, forma de pagamento e situação da entrega. Também dá para **clicar numa barra ou fatia** para filtrar, e clicar de novo desfaz.

### Exemplo de filtro aplicado: linha 911 + entregues

Com os dois filtros, a dashboard mostra 11 vendas e US$ 1,81 milhão (14% do total). Nesse recorte, 29% da receita veio de crédito, acima da média geral de 21%.

![Filtro 911 + Entregue](images/02_filtro_911_entregue.png)

| Filtro por estado (Texas) | Celular | Modo escuro |
|---|---|---|
| ![Texas](images/03_filtro_texas.png) | ![Celular](images/04_celular.png) | ![Modo escuro](images/05_modo_escuro.png) |

## Tratamento da base antes de ir para a IA

A base original tem **21 colunas**: cada campo em duas versões, a crua e a **sanitizada** no curso *Criando Agentes de Tratamento de Dados*. O tratamento está no script [`tratamento/preparar_base.py`](tratamento/preparar_base.py), e o resultado está em [`dados/base_tratada.csv`](dados/base_tratada.csv).

1. **Fiquei só com as colunas sanitizadas**, mais o `sale_id`.
2. **Removi os dados pessoais:** `customer_name` e `salesperson` não entraram. Como a base vai embutida no HTML, que é público, nenhum nome de pessoa aparece na dashboard.
3. **Converti para número** o preço (`"79500.00"` → `79500`), o ano-modelo e a quilometragem. Na planilha, eles vinham como texto.
4. **Datas `INVALID` viraram vazio.** São **24 vendas** com datas impossíveis na origem, como 30 de fevereiro e 31 de abril. Por isso, **nenhuma pergunta depende da data**. Os outros campos dessas vendas estão corretos e entram nos totais. A dashboard mostra essa nota de qualidade abaixo da tabela.
5. **Criei a coluna `linha`** a partir do modelo (`"911 Turbo S"` → `911`), agrupando 40 modelos em 6 linhas.
6. **Traduzi** as formas de pagamento e os status para português, e **agrupei os 10 status** em 3 situações: Entregue, Em andamento e Cancelada.
7. **Criei a coluna `credito`**, verdadeira para financiamento e leasing.

Para refazer: `python tratamento/preparar_base.py caminho/da/planilha.xlsx`. O script gera o CSV e atualiza os dados dentro do `index.html`.

## Ferramenta usada e o prompt

**Não usei o ChatGPT com Canvas nem um agente do ChatGPT.** A dashboard foi gerada com o **Claude Code**, um agente de IA da Anthropic que trabalha direto nos arquivos. É o mesmo tipo de caminho do agente da aula: ele recebeu a base, o pedido com as perguntas e a referência visual, e foi refinado em linguagem natural.

**O que veio desse caminho:**
- O agente testou a dashboard num navegador automatizado. Aplicou filtros, clicou nos gráficos, conferiu o console e tirou os prints.
- Ele também conferiu as respostas das perguntas de forma independente, com Python (pandas).

O prompt completo está em [`docs/prompt.md`](docs/prompt.md), com as decisões tomadas antes dele e o que mudou depois dos testes.

**Decisões tomadas a partir da análise da base:**
- **Estado em vez de cidade no filtro.** São 79 cidades para 100 vendas, então um filtro por cidade não recortaria nada. Essa era uma das ideias de evolução do desafio.
- **40 modelos agrupados em 6 linhas** e **10 status agrupados em 3 situações.**
- **A dependência de crédito em destaque** na pergunta 3.

**Ajustes depois de testar a primeira versão:**
- A concordância singular/plural na nota de qualidade.
- A fonte menor nos indicadores no celular, onde o valor quebrava em duas linhas.

## Visual

- **Paleta:** fundo off-white quente, cartões brancos, texto grafite e um único **acento vermelho-escuro** para o que importa. As cores de apoio são dourado e cinzas.
- **Tipografia:** Manrope nos títulos e Inter no texto.
- **Modo escuro** automático e **layout para celular**, sem rolagem horizontal.
- **Sem logotipo nem marca registrada:** é um projeto de estudo, sem relação oficial com a Porsche.

## Publicação

A dashboard é publicada pelo **GitHub Pages**, a partir da branch `main`, na pasta raiz (**Settings → Pages**). O `index.html` não precisa de servidor nem de build: os dados vão dentro dele, e o Chart.js e as fontes vêm por CDN.

## Estrutura

```
├── index.html                  a dashboard, arquivo único com os dados embutidos
├── dados/base_tratada.csv      base tratada, só colunas sanitizadas e sem nomes de pessoas
├── tratamento/preparar_base.py script de tratamento
├── docs/prompt.md              prompt usado e evolução até a versão final
├── images/                     prints da dashboard
└── README.md
```
