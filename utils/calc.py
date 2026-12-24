import pandas as pd
import numpy as np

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

    df.loc[df["Status_calc"] == "Em Aberto", ["SD", "DI"]] = 0

    di = pd.Series(0, index=df.index, dtype="Int64")
    di = di.mask(df["Status_calc"] == "Pago com Atraso", (pgto - venc).dt.days.astype("Int64"))
    di = di.mask(df["Status_calc"].isin(["Em Atraso", "Em Atraso Parcial"]),
                (base - venc).dt.days.astype("Int64"))
    df["DI"] = di.mask(df["Status_calc"] == "Verificar")

    return df

def get_client_insights(df):

    df_clients = df.groupby(["CNPJ", "Cliente"]).agg(
        Total_Titulos=pd.NamedAgg(column="CNPJ", aggfunc="count"),
        Total_Valor_Titulos_Vencidos=pd.NamedAgg(column="Valor", aggfunc=lambda x: x[df.loc[x.index, "Status_calc"] != "Em Aberto"].sum()),
        Total_SD=pd.NamedAgg(column="SD", aggfunc="sum"),
        Total_DI=pd.NamedAgg(column="DI", aggfunc="sum"),
        Media_DI=pd.NamedAgg(column="DI", aggfunc="mean"),
        Titulos_Em_Aberto=pd.NamedAgg(column="Status_calc", aggfunc=lambda x: (x == "Em Aberto").sum()),
        Titulos_Em_Atraso=pd.NamedAgg(column="Status_calc", aggfunc=lambda x: x.isin(["Em Atraso", "Em Atraso Parcial"]).sum()),
        Titulos_Pagos=pd.NamedAgg(column="Status_calc", aggfunc=lambda x: (x == "Pago").sum()),
        Titulos_Pagos_Com_Atraso=pd.NamedAgg(column="Status_calc", aggfunc=lambda x: (x == "Pago com Atraso").sum()),
    ).reset_index()

    df_clients["Media_DI"] = df_clients["Media_DI"].round(2)
    df_clients['Taxa_de_Inadimplencia'] = (df_clients['Titulos_Em_Atraso'] / df_clients['Total_Titulos']).round(3)
    df_clients['Taxa_de_Valor_Inadimplente'] = (df_clients['Total_SD'] / df_clients['Total_Valor_Titulos_Vencidos']).round(3)

    return df_clients

def get_months_insights(df):

    # mes/ano no formato MM/YYYY
    df['Mes_Ano'] = df['Vencimento'].dt.strftime('%m/%Y')

    df_months = df.groupby("Mes_Ano").agg(
        Total_Titulos=pd.NamedAgg(column="CNPJ", aggfunc="count"),
        Titulos_Atrasados_No_Mes=pd.NamedAgg(column="Status_calc", aggfunc=lambda x: x.isin(["Em Atraso", "Em Atraso Parcial", "Pago com Atraso"]).sum()),
        Titulos_Pagos=pd.NamedAgg(column="Status_calc", aggfunc=lambda x: (x == "Pago").sum()),
    ).reset_index()

    df_months['Taxa_de_Inadimplencia'] = (df_months['Titulos_Atrasados_No_Mes'] / df_months['Total_Titulos']).round(3)

    return df_months