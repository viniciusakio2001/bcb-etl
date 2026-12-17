import requests as r
from datetime import date

url_base = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados'
def gerar_intervalo(anos_inicio: int = 2000, anos_intervalo: int =1, anos_fim:int = date.today().year) -> tuple:
    """
    objetivo: percorrer de ano em ano ate o periodo atual

    args:
    -ano_inicio: periodo inicial (definido o valor padrao valor de 2000)
    -anos_intervalo: de quanto em quanto tempo(padrao definido de 1)
    -anos_fim: periodo final(definido ano final do periodo atual)

    returns:
    retorna a periodo inicial e o periodo final
    """
    lista = []

    for i in range(anos_inicio, anos_fim + 1, anos_intervalo):
        lista.append(i)
    return lista

def return_datas(anos: list) -> list[dict]:
    """
    objetivo: traz as data em um dicionario com DataInicial e Data Final

    args:
    -ano: recebe de uma lista os anos e itera sobre todos os anos

    retorna:
    retorna um dicionario com data inicial e data final e so considera ate a data atual
    """
    hoje = date.today()
    data_dict = []
    for ano in anos:
        data_final = min(date(ano,12, 31), hoje)
        data_dict.append({
            "DataInicial": f"01/01/{ano}",
            "DataFinal": data_final.strftime("%d/%m/%Y")
        })
    return data_dict


def get_api(data_dict: list[dict], codigo:int = 432)-> json:
    """
    objetivo: obter o retorno da api utilizando um for percorrendo a cada ano desde 2000 pois a api nos limita 10 anos de intervalo

    args:
    data_dict: recebe uma lista de dicionarios das datas inicial e datas finais
    codigo: codigo do selic, default 432 que e a meta selic

    returns:
    retorna a api com a data e o valor, e  caso no periodo nao tenha dado ele retorna que no periodo nao tinha resposta
    """
    retorno_json = []

    for data in data_dict:
        url = url_base.format(codigo=codigo) + f"?formato=json&dataInicial={data['DataInicial']}&dataFinal={data['DataFinal']}"
        response = r.get(url)
        response.raise_for_status()
        if not response.text.strip():
            raise ValueError(f"Resposta vazia para o periodo: {data}")
        try:
            dados = response.json()
        except ValueError:
            raise ValueError(
                f"Resposta nao e json para o periodo: {data}"
                f"Inicio do corpo: {response.text[:300]}"
            ) from None

        retorno_json.extend(dados)   
    return retorno_json

anos= gerar_intervalo()
janelas= return_datas(anos)
registros = get_api(janelas)
print(f"anos:{len(anos)}")
print(f"Janelas: {len(janelas)}")
print(f"registros: {len(registros)}")

data_unicas = {registro['data'] for registro in registros}
print(f"datas unicas: {len(data_unicas)}")
print(f"Valores vazios: {sum(1 for registro in registros if not registro['valor'].strip())}")