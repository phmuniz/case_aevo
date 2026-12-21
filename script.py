import pandas as pd

from utils.functions import fit_date_values, sanity_check

df = pd.read_excel('data/file.xlsx', sheet_name=0, dtype=str)

df = fit_date_values(df)

sanity_check(df)

df.to_csv('teste.csv', index=False)