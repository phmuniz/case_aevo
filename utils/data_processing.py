import pandas as pd
import numpy as np
import gspread
from gspread.utils import rowcol_to_a1

def fit_date_values(df):

    # datas
    emissao = df['Emissão']
    date_iso = pd.to_datetime(emissao, errors='coerce', format='ISO8601')
    date_br = pd.to_datetime(emissao, errors='coerce', format='mixed', dayfirst=True)
    df['Emissão'] = date_iso.fillna(date_br)

    vencimento = df['Vencimento']
    date_iso = pd.to_datetime(vencimento, errors='coerce', format='ISO8601')
    date_br = pd.to_datetime(vencimento, errors='coerce', format='mixed', dayfirst=True)
    df['Vencimento'] = date_iso.fillna(date_br)

    data_pagamento = df['Data Pagamento']
    date_iso = pd.to_datetime(data_pagamento, errors='coerce', format='ISO8601')
    date_br = pd.to_datetime(data_pagamento, errors='coerce', format='mixed', dayfirst=True)
    df['Data Pagamento'] = date_iso.fillna(date_br)

    # valores
    clean_value = (
        df['Valor'].astype(str)
        .str.replace("R$", "", regex=False)
        .str.replace(r"\s+", "", regex=True)
    )
    value_br = clean_value.str.contains(",", na=False)
    clean_value = clean_value.where(
        ~value_br,
        clean_value.str.replace(".", "", regex=False).str.replace(",", ".", regex=False)
    )
    df['Valor'] = pd.to_numeric(clean_value, errors='coerce')

    clean_value = (
        df['Valor Pago'].astype(str)
        .str.replace("R$", "", regex=False)
        .str.replace(r"\s+", "", regex=True)
    )
    value_br = clean_value.str.contains(",", na=False)
    clean_value = clean_value.where(
        ~value_br,
        clean_value.str.replace(".", "", regex=False).str.replace(",", ".", regex=False)
    )
    df['Valor Pago'] = pd.to_numeric(clean_value, errors='coerce')

    return df

def sanity_check(df, filename):

    with open(filename, "w", encoding="utf-8") as arquivo:

        arquivo.write("# Sanity Check Report\n")
        arquivo.write("===================\n\n")

        arquivo.write(f"### Total de linhas: {len(df)}\n\n")

        arquivo.write(f"### Resumo das colunas:\n")
        for column in df.columns:
            arquivo.write(f"\tColuna: {column}\n")
            arquivo.write(f"\tTipo de dado: {df[column].dtype}\n")
            arquivo.write(f"\tValores Nulos: {df[column].isnull().sum()}\n")
            arquivo.write(f"\tValores Únicos: {df[column].nunique()}\n")
            arquivo.write("\n\n")

        arquivo.write("### ID's repetidos:\n")
        duplicated_ids = df[df.duplicated(subset=['ID Título'], keep=False)]
        if not duplicated_ids.empty:
            arquivo.write(duplicated_ids.to_markdown(index=False))
        else:
            arquivo.write("\tNenhum registro encontrado.\n")

        arquivo.write("\n### CNPJ's associados a mais de um cliente:\n")
        cnpjs_multiple_clients = df.groupby('CNPJ').filter(lambda x: x['Cliente'].nunique() > 1)
        cnpjs_multiple_clients = cnpjs_multiple_clients.groupby('CNPJ', as_index=False)['Cliente'].agg(', '.join)
        if not cnpjs_multiple_clients.empty:
            arquivo.write(cnpjs_multiple_clients.to_markdown(index=False))
        else:
            arquivo.write("\tNenhum registro encontrado.\n")

        arquivo.write("\n### Clientes associados a mais de um CNPJ:\n")
        clients_multiple_cnpjs = df.groupby('Cliente').filter(lambda x: x['CNPJ'].nunique() > 1)
        clients_multiple_clients = clients_multiple_cnpjs.groupby('Cliente', as_index=False)['CNPJ'].agg(', '.join)
        if not clients_multiple_clients.empty:
            arquivo.write(clients_multiple_clients.to_markdown(index=False))
        else:
            arquivo.write("\tNenhum registro encontrado.\n")

        arquivo.write("\n### Data de emissão posterior a data de vencimento:\n")
        invalid_dates = df[df['Emissão'] > df['Vencimento']]
        if not invalid_dates.empty:
            arquivo.write(invalid_dates.to_markdown(index=False))
        else:
            arquivo.write("\tNenhum registro encontrado.\n")

        arquivo.write("\n### Data de pagamento sem valor pago e vice versa:\n")
        invalid_payments = df[(df['Data Pagamento'].notnull()) & (df['Valor Pago'].isnull()) | (df['Data Pagamento'].isnull()) & (df['Valor Pago'].notnull())]
        if not invalid_payments.empty:
            arquivo.write(invalid_payments.to_markdown(index=False))
        else:
            arquivo.write("\tNenhum registro encontrado.\n")

        arquivo.write("\n### Valor pago maior que valor do título:\n")
        overpaid_titles = df[df['Valor Pago'] > df['Valor']]
        if not overpaid_titles.empty:
            arquivo.write(overpaid_titles.to_markdown(index=False))
        else:
            arquivo.write("\tNenhum registro encontrado.\n")

def fit_issues(df):

    df = df.drop_duplicates()

    name = df["Cliente"].astype("string").str.strip().str.replace(r"\s+", " ", regex=True)

    def get_mode(s):
        moda = s.mode()
        return moda.iloc[0] if not moda.empty else pd.NA

    df["Cliente"] = name.groupby(df["CNPJ"]).transform(get_mode).fillna(name)

    assert (df.groupby("CNPJ")["Cliente"].nunique() <= 1).all()

    df["CNPJ"] = df["CNPJ"].groupby(df["Cliente"]).transform(get_mode).fillna(df["CNPJ"])

    assert (df.groupby("Cliente")["CNPJ"].nunique() <= 1).all()

    return df

'''
Colunas novas: SD(Saldo Devedor), DI(Dias de Inadimplência), Status

SD = Valor - Valor Pago

Se Data Vencimento >= Data Base e Data Pagamento é nula, então Status = Em Aberto -> DI = 0
Se Data Vencimento >= Data Base e Data Pagamento não é nula e SD<=0, então Status = Pago -> DI = 0
Se Data Vencimento >= Data Base e Data Pagamento não é nula e SD>0, então Status = Pago Parcial -> DI = 0

Se Data Vencimento < Data Base e SD > 0 e Data Pagamento é nula, então Status = Em Atraso -> DI = (Data Base - Data Vencimento)

Se Data Vencimento < Data Base e SD<=0 e Data Pagamento <= Data Vencimento, então Status = Pago -> DI = 0
Se Data Vencimento < Data Base e SD<=0 e Data Pagamento > Data Vencimento, então Status = Pago com Atraso -> DI = (Data Pagamento - Data Vencimento)
Se Data Vencimento < Data Base e SD>0 e Data Pagamento não é nula, então Status = Em Atraso Parcial -> DI = (Data Base - Data Vencimento)

'''

def calculate_status_and_di(df, base_date):

    base = pd.Timestamp(base_date)
    venc, pgto, valor = df["Vencimento"], df["Data Pagamento"], df["Valor"]

    # Só conta o que foi pago até a data base
    pago = df["Valor Pago"].fillna(0)
    pago_base = pago.where(pgto <= base, 0)

    df["SD"] = (valor - pago_base).round(2).clip(lower=0)

    verificar = (pgto.isna() != (pago == 0)) | venc.isna() | valor.isna()
    quitado = df["SD"] == 0
    vencido = venc < base
    parcial = (pago_base > 0) & ~quitado

    # A ordem importa: vale a primeira condição verdadeira
    df["Status_calc"] = np.select(
        [verificar, quitado & (pgto <= venc), quitado, vencido & parcial, vencido, parcial],
        ["Verificar", "Pago", "Pago com Atraso", "Em Atraso Parcial", "Em Atraso", "Pago Parcial"],
        default="Em Aberto",
    )

    di = pd.Series(0, index=df.index, dtype="Int64")
    di = di.mask(df["Status_calc"] == "Pago com Atraso", (pgto - venc).dt.days.astype("Int64"))
    di = di.mask(df["Status_calc"].isin(["Em Atraso", "Em Atraso Parcial"]),
                (base - venc).dt.days.astype("Int64"))
    df["DI"] = di.mask(df["Status_calc"] == "Verificar")

    return df

def send_to_sheets(df, planilha_id, aba, credencial="oauth_cliente.json"):
    dados = df.copy()

    # Datas viram o número de série do Sheets
    colunas_data = dados.select_dtypes("datetime").columns
    for col in colunas_data:
        dados[col] = (dados[col] - pd.Timestamp("1899-12-30")).dt.days

    # Vazios precisam ir como "": None manteria o valor antigo da célula
    dados = dados.astype(object).where(dados.notna(), "")
    valores = [dados.columns.tolist()] + dados.values.tolist()

    gc = gspread.oauth(
        scopes=["https://www.googleapis.com/auth/spreadsheets"],
        credentials_filename=credencial,
        authorized_user_filename="token.json",
    )
    ws = gc.open_by_key(planilha_id).worksheet(aba)
    ws.resize(rows=len(valores), cols=len(dados.columns))
    ws.update(valores, "A1", value_input_option="RAW")

    for col in colunas_data:
        n = dados.columns.get_loc(col) + 1
        intervalo = f"{rowcol_to_a1(2, n)}:{rowcol_to_a1(len(valores), n)}"
        ws.format(intervalo, {"numberFormat": {"type": "DATE", "pattern": "dd/mm/yyyy"}})

    # Verificação: linhas na planilha = linhas do DataFrame
    gravadas = len(ws.col_values(1)) - 1
    assert gravadas == len(df), f"Enviadas {len(df)} linhas, gravadas {gravadas}"