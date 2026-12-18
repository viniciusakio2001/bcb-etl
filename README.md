# bcb-etl

Pipeline de dados de ponta a ponta que coleta a série histórica da **meta Selic** da API pública SGS do Banco Central do Brasil, trata os dados com pandas e carrega o resultado em uma tabela no **PostgreSQL**.

Projeto de portfólio construído para praticar os fundamentos de engenharia de dados: consumo de API, tratamento e tipagem de dados, carga em banco relacional e organização do código em módulos de ETL (extração, transformação e carga).

## O que o pipeline faz

1. **Extração** (`extract.py`) — consulta a API SGS do Banco Central em janelas anuais, de 2000 até o ano atual. A coleta é fatiada ano a ano porque a API limita o intervalo máximo de consulta; cada janela retorna os registros em JSON e todos são consolidados em uma única lista.
2. **Transformação** (`transform.py`) — converte o retorno da API em um DataFrame tipado: `data` como data, `valor` como numérico, ordenado cronologicamente, com a coluna `serie` identificando o indicador.
3. **Carga** (`load.py`) — conecta no PostgreSQL via SQLAlchemy (driver psycopg), executa o DDL da tabela de destino, limpa a tabela com `TRUNCATE` e carrega o DataFrame completo. Como a carga é uma recarga total a partir da fonte, reexecutar o pipeline não duplica registros.

## Fonte de dados

API SGS (Sistema Gerenciador de Séries Temporais) do Banco Central — pública, sem autenticação:

```
https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados?formato=json&dataInicial=dd/MM/aaaa&dataFinal=dd/MM/aaaa
```

Série coletada atualmente:

| Série | Código SGS | Descrição |
|---|---|---|
| `selic_meta` | 432 | Taxa de juros — meta Selic definida pelo Copom (% ao ano) |

A estrutura já suporta múltiplas séries: basta adicionar novos pares nome/código no dicionário `serie` em `config.py` (por exemplo, dólar comercial = 1, IPCA mensal = 433).

## Tabela de destino

`bcb_serie`, com uma linha por data:

| Coluna | Tipo | Descrição |
|---|---|---|
| `serie` | texto | Nome do indicador (ex.: `selic_meta`) |
| `data` | data | Data de referência do valor |
| `valor` | numérico | Valor do indicador na data |

Exemplo de consulta após a carga:

```sql
SELECT data, valor
FROM bcb_serie
WHERE serie = 'selic_meta'
ORDER BY data DESC
LIMIT 10;
```

## Como executar

Pré-requisitos: Python 3.10+ e um PostgreSQL acessível.

```bash
git clone https://github.com/viniciusakio2001/bcb-etl.git
cd bcb-etl
pip install -r requirements.txt
```

Crie um arquivo `.env` na raiz do projeto com as credenciais do banco (o `.env` não é versionado):

```env
PG_BANCO=nome_do_banco
PG_HOST=localhost
PG_PORT=5432
PG_USUARIO=seu_usuario
BCB_PG_PASSWORD=sua_senha
```

Depois execute o pipeline:

```bash
python main.py
```

A saída mostra a quantidade de anos e janelas consultadas, os registros recebidos da API e o total de linhas carregadas no banco.

## Estrutura do projeto

```
bcb-etl/
├── main.py          # orquestra extração → transformação → carga
├── config.py        # parâmetros da API (séries, período) e do banco via .env
├── extract.py       # janelas anuais e consumo da API SGS
├── transform.py     # JSON da API → DataFrame tipado (serie, data, valor)
├── load.py          # conexão SQLAlchemy e carga na tabela bcb_serie
├── sql/
│   └── ddl_tabela.sql   # DDL da tabela de destino
├── test.py          # verificação manual de conectividade com a API
└── requirements.txt
```

## Decisões técnicas

- **Coleta em janelas anuais**: a API SGS limita o intervalo de consulta, então o histórico desde 2000 é buscado ano a ano e consolidado em memória antes da carga.
- **Validação na extração**: respostas vazias ou fora do formato JSON levantam erro com o período e o início do corpo da resposta, em vez de falharem silenciosamente.
- **Tipagem explícita na transformação**: datas e valores chegam como texto da API e são convertidos com `pd.to_datetime` e `pd.to_numeric` com `errors="raise"` — dado inválido quebra o pipeline em vez de entrar sujo no banco.
- **Recarga total idempotente**: `TRUNCATE` + carga completa a cada execução. Para o volume desta série, é mais simples e seguro do que controlar carga incremental.
- **Credenciais fora do código**: conexão e senha vêm de variáveis de ambiente via `.env`; nada sensível é versionado.
- **Código modular com docstrings e type hints**: cada etapa do ETL vive no seu módulo, com objetivo, argumentos e retorno documentados.

## Stack

Python · pandas · requests · SQLAlchemy · psycopg · PostgreSQL · python-dotenv

## Próximos passos

- Adicionar as séries de dólar (1) e IPCA (433) ao dicionário de séries.
- Carga incremental com upsert, buscando apenas o período ainda não carregado.
- Testes automatizados com pytest para extração e transformação.
- Orquestração com Apache Airflow e execução via Docker.
