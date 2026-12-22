import pandas as pd

from utils.functions import fit_date_values, sanity_check, fit_issues

df = pd.read_excel('data/file.xlsx', sheet_name=0, dtype=str)

df = fit_date_values(df)

sanity_check(df, 'initial_sanity_check.md')

df = fit_issues(df)

sanity_check(df, 'final_sanity_check.md')

df.to_csv('teste.csv', index=False)