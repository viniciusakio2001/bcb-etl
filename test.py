import requests

url: str = (
    "https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados"
    "?formato=json&dataInicial=01/01/2000&dataFinal=31/12/2000"
)
resposta: requests.Response = requests.get(url, timeout=30)
print("Status:", resposta.status_code)
print("Tipo:", resposta.headers.get("Content-Type"))
print(resposta.text[:200])