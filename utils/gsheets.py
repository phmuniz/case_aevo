import pandas as pd
import gspread
from gspread.utils import rowcol_to_a1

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