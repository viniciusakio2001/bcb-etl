from extract import gerar_intervalo, get_api, return_datas
from transform import transformar
from config import serie,ano_final, ano_inicial
from load import criar_engine, carregar
import pandas as pd


def main() -> None:
    """
    objetivo:
        pipeline executado da extracao tranformacao e carregamento dos dados
    """
    anos= gerar_intervalo(ano_inicial,1, ano_final)
    janelas= return_datas(anos)
    print(f"anos:{len(anos)}")
    print(f"Janelas: {len(janelas)}")

    partes = []
    for nome, codigo in serie.items():
        registros = get_api(janelas, codigo=codigo)
        print(f"Registros Recebidos: {len(registros)}")
        partes.append(transformar(registros=registros, nome_serie=nome))
        
    tabela = pd.concat(partes, ignore_index=True)
    engine = criar_engine()
    total = carregar(tabela, engine)
    print(f"{total} linhas carregadas no banco")

if __name__ == "__main__":
    main()