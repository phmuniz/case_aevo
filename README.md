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

### Task 2: Diagnóstico e Proposta do Fluxo de Cobrança

<img src="assets/fluxo.png" />

#### Relato
`
"Todo dia 5 eu exporto do ERP os títulos vencidos e cruzo com a nossa planilha de controle, porque
nem todo pagamento é baixado no ERP na hora. Às vezes o banco demora para mandar o retorno, às
vezes a gente esquece de dar baixa. Depois eu busco o e-mail do financeiro de cada cliente no CRM.
Muitos estão desatualizados, aí pergunto ao comercial pelo Microsoft Teams. Escrevo os e-mails um a
um, adaptando o tom conforme o atraso. Anoto na planilha que cobrei, quando lembro. Se passou de
15 dias, aviso o vendedor pelo Microsoft Teams para ele ligar. Já aconteceu de cobrarmos cliente que
tinha pago, e ele ficou bem chateado. Cliente que pagou só uma parte eu trato caso a caso. No total,
leva uns dois dias por mês, e no meio do mês ninguém olha a inadimplência.”
`

#### Diagnóstico
O processo possui diversos problemas que colocam em risco a segurança da empresa e dos próprios clientes durante a cobrança. Podemos destacar, dentre eles:

**1. Baixa manual dos boletos:** com a responsabilidade da baixa nas mãos de uma pessoa, o controle deste processo é dificultado. Principalmente em momentos de grande fluxo de emissão e cobrança dos títulos, o risco de que ocorra falha humana é enorme, e como esta etapa faz parte da coleta dos dados, qualquer falha nela impacta todo o fluxo de cobrança, gerando uma insatisfação do cliente ao final do processo.

**2. Inconsistência dos e-mails cadastrados:** este é outro problema muito grave e que também faz parte da obtenção dos dados, portanto impactando em todo o processo. Um e-mail desatualizado pode fazer com que um cliente nunca receba de fato uma cobrança, causando uma grande falha de comunicação. Pelo relato, fica claro que esta informação não é perdida, e o setor comercial tem acesso a ela. Com isso, é necessária uma integração destas partes.

**3. Controle manual dos e-mails  de cobrança:** este é um processo que pode facilmente ser automatizado e que demanda muito tempo e retrabalho dos funcionários. Com a cobrança manual, o impacto é principalmente na produtividade do funcionário e de todo o fluxo em si. A automatização desta etapa geraria mais tempo para os funcionários manterem o controle das cobranças e gerar insights sobre a inadimplência que possam ser úteis para as decisões do financeiro da empresa.

#### Proposta do Fluxo de Cobrança

**Sistema Único de Cobrança:** o processo de cobrança é de suma importância para os negócios da empresa e por isso merece um sistema dedicado a isso. A construção de um software garantiria a emissão e o recebimento dos pagamentos sem a dependência de trabalho manual e o risco de eventuais inconsistências. Isso seria proporcionado por uma integração via API e WebHook com o banco utilizado pela empresa para receber os pagamentos. Este sistema poderia também ser integrado ao sistema do comercial, de modo a manter o e-mail de cadastro dos clientes sempre o mais atualizado.

**Processo de BI integrado:** periodicamente, um script, semelhante ao desenvolvido na Task 1, faria uma consulta ao banco de dados do sistema de cobrança e obteria os dados formatados de forma semelhante a planilha disponibilizada no case. O script prepara os dados para que possam ser exibidos os insights em uma ferramenta de BI, como o Looker Studio. Todo este processo seria automatizado, bem como o envio de e-mail de cobrança aos clientes inadimplentes há até 14 dias (ajustando o tom do e-mail para cada intervalo de atraso), e um e-mail para o vendedor com o relatório dos clientes inadimplentes há mais de 15 dias para que ele possa fazer a ligação.

**Fluxo do Processo:** o sistema emite o boleto através da integração com o banco. O cliente pode visualizar o boleto pelo sistema, além de recebê-lo no e-mail. Assim que o cliente pagar, o banco comunica o sistema via WebHook, que por sua vez da baixa no pagamento e atualiza o banco de dados. A cada 14 dias (no início, no meio e no final de cada mês), o script é executado, programado por uma ferramenta de automação como o N8N, atualizando os insights no dashboard de BI e enviando os e-mails de cobrança aos clientes e o relatório de clientes inadimplentes há mais de 15 dias ao vendedor.