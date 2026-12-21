import pandas as pd

def fit_date_values(df):

    df[['Emissão', 'Vencimento', 'Data Pagamento']] = df[['Emissão', 'Vencimento', 'Data Pagamento']].apply(pd.to_datetime, errors='coerce', format='mixed')
    df[['Valor', 'Valor Pago']] = df[['Valor', 'Valor Pago']].apply(pd.to_numeric, errors='coerce')

    return df

def sanity_check(df):

    with open("sanity_check.md", "w", encoding="utf-8") as arquivo:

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
            arquivo.write('Tabela em markdown:\n\n')
            arquivo.write(cnpjs_multiple_clients.to_markdown(index=False))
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