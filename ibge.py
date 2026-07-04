import requests
import pyodbc

# API do IBGE (UFs)
url = "https://servicodados.ibge.gov.br/api/v1/localidades/estados"

response = requests.get(url)
dados = response.json()

# Conexão SQL Server
conexao = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=ECFP501D1371321;"
    "DATABASE=bd_teste;"
    "Trusted_Connection=yes;"
)

cursor = conexao.cursor()

for estado in dados:
    cursor.execute("""
        INSERT INTO dbo.Estados
        (IdEstado, Sigla, Nome)
        VALUES (?, ?, ?)
    """,
    estado["id"],
    estado["sigla"],
    estado["nome"])

conexao.commit()

cursor.close()
conexao.close()