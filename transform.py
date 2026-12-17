import pandas as pd

def transformar(registros: list[dict[str, str]], nome_serie: str)-> pd.DataFrame:
    df: pd.DataFrame = pd.DataFrame(registros)
    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df["valor"] = pd.to_numeric(df["valor"], errors="raise")
    df = df.sort_values("data").reset_index(drop=True)
    df["serie"] = nome_serie
    return df[["serie", "data", "valor"]]