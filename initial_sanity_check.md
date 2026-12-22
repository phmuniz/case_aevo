# Sanity Check Report
===================

### Total de linhas: 311

### Resumo das colunas:
	Coluna: ID Título
	Tipo de dado: str
	Valores Nulos: 0
	Valores Únicos: 307


	Coluna: Cliente
	Tipo de dado: str
	Valores Nulos: 0
	Valores Únicos: 64


	Coluna: CNPJ
	Tipo de dado: str
	Valores Nulos: 0
	Valores Únicos: 45


	Coluna: Nº NF
	Tipo de dado: str
	Valores Nulos: 0
	Valores Únicos: 304


	Coluna: Emissão
	Tipo de dado: datetime64[us]
	Valores Nulos: 0
	Valores Únicos: 21


	Coluna: Vencimento
	Tipo de dado: datetime64[us]
	Valores Nulos: 4
	Valores Únicos: 35


	Coluna: Valor
	Tipo de dado: float64
	Valores Nulos: 0
	Valores Únicos: 12


	Coluna: Data Pagamento
	Tipo de dado: datetime64[us]
	Valores Nulos: 63
	Valores Únicos: 132


	Coluna: Valor Pago
	Tipo de dado: float64
	Valores Nulos: 63
	Valores Únicos: 17


	Coluna: Status
	Tipo de dado: str
	Valores Nulos: 0
	Valores Únicos: 3


	Coluna: Responsável
	Tipo de dado: str
	Valores Nulos: 0
	Valores Únicos: 2


### ID's repetidos:
| ID Título   | Cliente                       | CNPJ               |   Nº NF | Emissão             | Vencimento          |   Valor | Data Pagamento      |   Valor Pago | Status    | Responsável   |
|:------------|:------------------------------|:-------------------|--------:|:--------------------|:--------------------|--------:|:--------------------|-------------:|:----------|:--------------|
| T-1153      | TecnoPeças Industrial Ltda    | 16.425.247/0001-90 |    4964 | 2026-08-21 00:00:00 | 2026-09-20 00:00:00 |  4875.9 | 2026-09-19 00:00:00 |       4875.9 | Pago      | Rafael        |
| T-1153      | TecnoPeças Industrial Ltda    | 16.425.247/0001-90 |    4964 | 2026-08-21 00:00:00 | 2026-09-20 00:00:00 |  4875.9 | 2026-09-19 00:00:00 |       4875.9 | Pago      | Rafael        |
| T-1163      | Contabilidade Exata Ltda      | 58.464.506/0001-31 |    4974 | 2026-08-22 00:00:00 | 2026-09-15 00:00:00 |  1450   | NaT                 |        nan   | Em aberto | Rafael        |
| T-1163      | Contabilidade Exata Ltda      | 58.464.506/0001-31 |    4974 | 2026-08-22 00:00:00 | 2026-09-15 00:00:00 |  1450   | NaT                 |        nan   | Em aberto | Rafael        |
| T-1174      | Construtora Horizonte Ltda    | 88.093.208/0001-43 |    4985 | 2026-09-20 00:00:00 | 2026-10-05 00:00:00 |  9800   | 2026-10-10 00:00:00 |       9800   | Pago      | Rafael        |
| T-1174      | Construtora Horizonte Ltda    | 88.093.208/0001-43 |    4985 | 2026-09-20 00:00:00 | 2026-10-05 00:00:00 |  9800   | 2026-10-10 00:00:00 |       9800   | Pago      | Rafael        |
| T-1236      | Gráfica Impressão Rápida Ltda | 94.948.214/0001-38 |    5047 | 2026-10-21 00:00:00 | 2026-11-20 00:00:00 |  1890   | NaT                 |        nan   | Em aberto | Carla         |
| T-1236      | Gráfica Impressão Rápida Ltda | 94.948.214/0001-38 |    5047 | 2026-10-21 00:00:00 | 2026-11-20 00:00:00 |  1890   | NaT                 |        nan   | Em aberto | Carla         |
### CNPJ's associados a mais de um cliente:
| CNPJ               | Cliente                                                                                                                                                                                                                         |
|:-------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 01.610.550/0001-95 | Hotel  Mar Azul Ltda, Hotel Mar Azul Ltda, Hotel Mar Azul Ltda, Hotel Mar Azul Ltda, Hotel Mar Azul Ltda, Hotel Mar Azul Ltda                                                                                                   |
| 16.425.247/0001-90 | TecnoPeças Industrial Ltda, TecnoPeças Industrial Ltda, TecnoPeças Industrial Ltda, TecnoPeças Industrial Ltda, TecnoPeças Industrial Ltda, TecnoPeças Industrial Ltda, TecnoPeças  Industrial Ltda, TecnoPeças Industrial Ltda |
| 21.571.164/0001-49 | Ótica Visão Clara Ltda, Ótica  Visão Clara Ltda, Ótica Visão Clara Ltda, Ótica Visão Clara Ltda, Ótica Visão Clara Ltda                                                                                                         |
| 26.714.751/0001-63 | Escola Novo Saber Ltda, Escola  Novo Saber Ltda, Escola Novo Saber Ltda, Escola Novo Saber Ltda, Escola Novo Saber Ltda, Escola Novo Saber Ltda, Escola Novo Saber Ltda                                                         |
| 29.787.534/0001-91 | Logística Rota Sul, Logística Rota Sul Ltda, Logistica Rota Sul Ltda, Logística Rota Sul Ltda, Logistica Rota Sul Ltda, Logística Rota Sul Ltda, Logística Rota Sul Ltda                                                        |
| 35.577.879/0001-13 | Cerâmica Barro Vermelho Ltda, Cerâmica Barro Vermelho Ltda , Cerâmica Barro Vermelho Ltda, Cerâmica Barro Vermelho Ltda, Cerâmica Barro Vermelho Ltda, Cerâmica Barro Vermelho Ltda, Cerâmica Barro Vermelho Ltda               |
| 45.842.108/0001-60 | HOSPITAL SANTA CLARA, Hospital Santa Clara Ltda, Hosp. Santa Clara Ltda, Hospital Santa Clara Ltda, Hosp. Santa Clara Ltda, Hospital Santa Clara Ltda, Hospital Santa Clara Ltda, HOSPITAL SANTA CLARA LTDA                     |
| 54.751.779/0001-06 | Cooperativa Terra Boa, Cooperativa Terra Boa, Cooperativa Terra Boa, Cooperativa Terra Boa, Cooperativa Terra Boa, Cooperativa Terra Boa, Cooperativa Terra Boa, COOPERATIVA TERRA BOA                                          |
| 58.464.506/0001-31 | CONTABILIDADE EXATA LTDA, Contabilidade Exata Ltda, Contabilidade Exata Ltda, CONTABILIDADE EXATA LTDA, Contabilidade Exata Ltda, Contabilidade Exata Ltda, Contabilidade Exata, Contabilidade Exata Ltda, Contabilidade Exata  |
| 72.731.778/0001-81 | Grupo Vale Verde Ltda, Grupo Vale Verde, Grupo Vale Verde Ltda, GRUPO VALE VERDE LTDA, GRUPO VALE VERDE LTDA, Grupo Vale Verde Ltda, Grupo Vale Verde Ltda                                                                      |
| 94.055.761/0001-94 | ALFA TECH, Alfa Tech Ltda, ALFA TECH, Alfa Tech Ltda, Alfa Tech Ltda, Alfa Tech Ltda, Alfa Tech LTDA.                                                                                                                           |
| 99.065.939/0001-00 | Energia Limpa Soluções S.A., Energia Limpa Soluções S.A., Energia Limpa Soluções S.A., Energia Limpa Soluções S.A., Energia Limpa Soluções S.A. , Energia Limpa Soluções S.A., Energia Limpa Soluções S.A.                      |
### Clientes associados a mais de um CNPJ:
| Cliente             | CNPJ                                                                                               |
|:--------------------|:---------------------------------------------------------------------------------------------------|
| Hotel Mar Azul Ltda | 01.640.550/0001-95, 01.610.550/0001-95, 01.610.550/0001-95, 01.610.550/0001-95, 01.610.550/0001-95 |
### Data de emissão posterior a data de vencimento:
	Nenhum registro encontrado.

### Data de pagamento sem valor pago e vice versa:
	Nenhum registro encontrado.

### Valor pago maior que valor do título:
	Nenhum registro encontrado.
