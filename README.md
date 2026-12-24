# Case AEVO

### Task 1: Análise de Inadimplência de Títulos no Período de Julho a Dezembro de 2026

<img src="assets/image.png" />

#### Ferramentas Utilizadas
Para desenvolver esta tarefa foram utilizadas as seguintes ferramentas:

- Python, com a biblioteca Pandas
- Google Sheets
- Looker Studio

#### Etapas do Processo

**1. Tratamento dos dados e Sanity Check:** inicialmente foi identificada de forma visual que havia dados em formatos despadronizados, como as datas e os valores em dinheiro. Com isso, foi feito uma padronização dessas colunas utilizando Pandas. Após isso foi feito um sanity check para conferir possíveis inconsistências na base. O resultado deste processo pode ser conferido em `sanity_check/initial_sanity_check`. Encontrada estas inconsistências, elas foram tratadas e novamente foi feito um sanity check para conferir se estava tudo resolvido quanto a esses problemas. Esta nova conferência está disponível em `sanity_check/final_sanity_check`.

**2. Cálculo de insights para a inadimplência:** com os dados tratados, foi possível partir para a análise dos dados. Para isso, foram calculados insights como o saldo devedor de cada título, a quantos dias o título está/ficou inadimplente e a definição de um novo status para cada título (este passo foi importante, pois a definição do status anteriormente foi feita de forma manual, portanto não era confiável. Além disso, novos status mais específicos foram criados). Também foram calculadas métricas individuais para cada cliente e para cada mês. Todos estes cálculos foram realizados no script, utilizando Pandas, de modo a criar uma camada prata e ouro antes da exibição no dashboard, que fica responsável apenas por exibir os insights.

**3. Envio dos dados para o Google Sheets e exibição do dashboard no Looker Studio:** esta etapa foi escolhida já visando uma solução de automação deste processo. Como a ferramenta de BI escolhida para o dashboard foi o Looker Studio, o Google Sheets possui integração nativa com esta ferramenta, sendo facilitado o processo de atualização do Dashboard a cada evento de execução do script. O Google Sheets com os dados tratados e insights calculados, bem como o dashboard estão disponíveis nos links abaixo:

- [Google Sheets camada ouro dos dados](https://docs.google.com/spreadsheets/d/1MOslEynMEnaDQkIxzXtBRW9fmSK5wq2sFdy28lxIuUI/edit?usp=sharing)
- [Dashboard da Análise de Inadimplência](https://datastudio.google.com/reporting/95395007-88c9-4706-9f70-a66cff20b925)