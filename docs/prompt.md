# Prompt da dashboard

Este é o pedido que gerou a dashboard, já com as decisões da versão final. Ele também pode ser colado no ChatGPT com Canvas, junto com o arquivo `dados/base_tratada.csv`.

---

Crie uma dashboard em **HTML, arquivo único** (`index.html`), em português do Brasil, com os dados de vendas do CSV anexo embutidos no próprio arquivo como JSON. Use **Chart.js** por CDN. Não use nenhum outro arquivo.

**Contexto:** são 100 vendas de carros de uma base de estudo, com valores em dólar. As colunas são: `id`, `data` (pode estar vazia), `modelo`, `linha` (911, 718, Taycan, Macan, Cayenne e Panamera), `ano_modelo`, `preco`, `milhas`, `pagamento`, `cidade`, `estado`, `status`, `situacao` (Entregue, Em andamento ou Cancelada) e `credito` (verdadeiro para financiamento e leasing).

**Responda a três perguntas de negócio, cada uma num cartão com o título em forma de pergunta, uma linha explicando por que ela importa, o gráfico e uma frase de resposta calculada com os dados filtrados:**
1. *Quais linhas de modelo trazem mais receita, e com que ticket médio?* Use barras horizontais, ordenadas, com a líder destacada. Na resposta, diga a linha líder, a % da receita e a linha de maior ticket médio.
2. *Em quais estados a receita se concentra?* Use barras verticais com os 10 estados de maior receita e os 3 primeiros destacados. Na resposta, diga a % da receita dos 3 primeiros.
3. *Como os clientes pagam, e quanto depende de crédito?* Use um gráfico de rosca por forma de pagamento, com financiamento e leasing destacados. Na resposta, diga a % da receita via crédito e a forma mais usada.

**Indicadores de topo:** receita, número de vendas, ticket médio, % da receita já entregue e número de vendas canceladas, com o valor delas.

**Filtros**, numa barra fixa no topo: linha, estado, ano-modelo, pagamento e situação, com a opção "Todos" e um botão "Limpar filtros". Clicar numa barra ou fatia também filtra, e clicar de novo desfaz. Tudo se atualiza junto.

**Tabela** das vendas do recorte atual, da mais cara para a mais barata. Abaixo dela, uma nota de qualidade dos dados: quantas vendas do recorte têm data inválida na origem.

**Visual:**
- Fundo off-white quente e cartões brancos.
- Texto grafite e um único acento vermelho-escuro (`#a3112c`) para destaques. Use dourado e cinzas como cores de apoio.
- Títulos em **Manrope** e texto em **Inter** (Google Fonts).
- Cantos arredondados, sem sombras pesadas, modo escuro automático e layout que funcione no celular.
- Não use logotipo nem marca registrada. Indique que os dados são fictícios.

---

## Decisões tomadas antes de escrever o prompt

Estas escolhas saíram da análise da base, antes de gerar a primeira versão:

| Decisão | Por quê |
|---|---|
| Filtro por **estado** em vez de cidade | São 79 cidades para 100 vendas, quase uma por venda, e um filtro por cidade não recortaria nada. Com 33 estados, já aparecem concentrações |
| Agrupar os 40 modelos em **6 linhas** | 40 barras seriam ilegíveis, e a maioria dos modelos tem só 2 a 4 vendas |
| Agrupar os 10 status de entrega em **3 situações** | "Pending", "Pending Review", "Awaiting Review"... são variações do mesmo estágio |
| Destacar **crédito** (financiamento e leasing) na pergunta 3 | Sem esse recorte, o gráfico de pagamento só mostraria fatias, sem responder a nada |
| Nenhuma pergunta usa a **data** | 24 das 100 vendas têm data inválida na origem |

## O que mudou depois de testar a primeira versão

| Problema encontrado no teste | Correção |
|---|---|
| A nota de qualidade dizia "1 das 11 vendas **têm**" | Concordância singular/plural automática |
| No celular, o valor "US$ 128 mil" quebrava em duas linhas nos indicadores | Fonte menor nos indicadores e gráficos mais baixos em telas pequenas |
| No primeiro print com filtro, dois gráficos saíram vazios | Não era defeito da dashboard: o print foi tirado durante a animação dos gráficos. Os prints passaram a esperar a animação terminar |
