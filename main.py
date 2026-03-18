import subprocess
import os
import time
import json
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv(".env")

dbeaver_path = os.getenv("DBEAVER_PATH")
access_token = os.getenv("ACCESS_TOKEN")
databases = os.getenv("DATABASES").split(',')
disconnect = f'{dbeaver_path} -disconnectAll'

# Executa comando para captura do token no PowerShell
def gerar_token():
    # Executa o comando no PowerShell
    command = access_token
    result = subprocess.run(["powershell", "-Command", command], capture_output=True, text=True)
    # Converte a saída JSON para um dicionário Python
    token_data = json.loads(result.stdout)
    # Captura o accessToken
    # print(token_data['accessToken'])
    return token_data['accessToken']

# Executa comando no PowerShell
def command_powershell(command):
    subprocess.run(["powershell", "-Command", command], check=True)
    time.sleep(3)

# Conectar ao DBeaver via PowerShell
def main():
    try:
        con = []
        print("Conectando...")
        token = gerar_token()
        command_powershell(disconnect)
        # Gera os comandos para serem executados no PowerShell
        for db_name in databases:
            con.append(f'-con "name={db_name}|password={token}"')
        con_txt = " ".join(con)
        command = f'{dbeaver_path} {con_txt}'
        command_powershell(command)
    except Exception as e:
        print(f"Erro inesperado: {e}")

if __name__=='__main__':
    main()