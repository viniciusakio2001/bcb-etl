import os
from dotenv import load_dotenv
from typing import final
from datetime import date

load_dotenv()
# configuracao do banco
db_name = os.getenv("PG_BANCO")
db_password = os.getenv("PG_PASSWORD")
pg_host = os.getenv("PG_HOST")
pg_port= int(os.getenv("PG_PORT"))
pg_user = os.getenv("PG_USUARIO")
user_password = os.getenv("BCB_PG_PASSWORD")

#parametros da API
ano_inicial = 2000
ano_final = date.today().year
serie = {"selic_meta": 432}
