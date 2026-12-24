import pandas as pd
from utils.data_processing import fit_date_values, sanity_check, fit_issues
from utils.calc import calculate_status_and_di, get_client_insights
from utils.gsheets import send_to_sheets
import os
from dotenv import load_dotenv

load_dotenv()
ID_SHEET = os.getenv("ID_SHEET")
BASE_DATE = '2026-11-30'

df = pd.read_excel('data/file.xlsx', sheet_name=0, dtype=str)

df = fit_date_values(df)

sanity_check(df, 'sanity_check/initial_sanity_check.md')

df = fit_issues(df)

sanity_check(df, 'sanity_check/final_sanity_check.md')

df = calculate_status_and_di(df, BASE_DATE)

df_clients = get_client_insights(df)

send_to_sheets(df, planilha_id=ID_SHEET, aba="titulos", credencial="oauth_cliente.json")
send_to_sheets(df_clients, planilha_id=ID_SHEET, aba="clientes", credencial="oauth_cliente.json")