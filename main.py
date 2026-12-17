from extract import gerar_intervalo, get_api, return_datas
from transform import transformar
from config import serie,ano_final, ano_inicial
import pandas as pd


def main() -> None:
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
if __name__ == "__main__":
    main()