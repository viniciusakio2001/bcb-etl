import pandas as pd

def transformar(registros: list[dict[str, str]], nome_serie: str)-> pd.DataFrame:
    """
    objetivo: 
        tratar o dado que recebemos da api tranformando a data que recebemos em texto tranformando do tipo date e o valor que recebemos tranformamos em numerico
    args:
        registros: json que recebemos da api
        nome_serie: index do dataframe

    return:
        retorna o dataframe com as colunas serie, data e o valor da api
    """
    df: pd.DataFrame = pd.DataFrame(registros)
    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df["valor"] = pd.to_numeric(df["valor"], errors="raise")
    df = df.sort_values("data").reset_index(drop=True)
    df["serie"] = nome_serie
    return df[["serie", "data", "valor"]]