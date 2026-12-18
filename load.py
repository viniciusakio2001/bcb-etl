import os
from sqlalchemy import create_engine, URL, text
from sqlalchemy.engine import Engine
import pandas as pd
from config import db_name, db_password, pg_user, user_password, pg_host, pg_port

tabela_destino = "bcb_serie"
caminho = "./sql/ddl_tabela.sql"

with open(caminho, mode="r", encoding="utf-8") as sql:
    comando_ddl = sql.read()

def criar_engine() -> Engine:
    """
    objetivo:
        realizar a conexao com o banco de dados utilizando as variaveis do ambiente
    """
    senha = os.getenv("BCB_PG_PASSWORD")
    if not senha:
        raise RuntimeError("defina a variavel 'BCB_PG_PASSWORD' no arquivo .env antes de executar")
    url = URL.create(
        drivername="postgresql+psycopg",
        username=pg_user,
        password=user_password,
        host=pg_host,
        port=pg_port,
        database=db_name
    )
    return create_engine(url)

def carregar(df: pd.DataFrame, engine: Engine) -> int:
    """
    objetivo: 
        carregar os dados para o banco de dados
    args:
        df: dataframe do pandas da API
        engine: conexao do banco
    return:
        quantidade de linhas que possui no df
    """
    colunas = df[["serie", "data", "valor"]]
    with engine.begin() as conexao:
        conexao.execute(text(comando_ddl))
        conexao.execute(text(f"TRUNCATE TABLE {tabela_destino}"))
        colunas.to_sql(tabela_destino, conexao, if_exists="append", index=False)
    return len(colunas)
