import requests

url: str = (
    "https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados"
    "?formato=json&dataInicial=01/01/2026&dataFinal=16/12/2026"
)
resposta: requests.Response = requests.get(url, timeout=30)
print("Status:", resposta.status_code)
print("Tamanho do corpo:", len(resposta.text))
print(resposta.text[:300])
