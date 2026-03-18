# PostgreSQL Connector - DBeaver Automation

Aplicação em Python que automatiza a conexão com múltiplos bancos de dados PostgreSQL através do DBeaver, utilizando autenticação por token dinâmico.

## Descrição

Este script automatiza o processo de conexão com bancos de dados PostgreSQL usando o DBeaver. Ele:

- Gera um token de acesso dinâmico via PowerShell
- Desconecta todas as conexões anteriores do DBeaver
- Conecta automaticamente a múltiplos bancos de dados configurados
- Gerencia credenciais de forma segura através de variáveis de ambiente

## Recursos

- Autenticação por token dinâmico
- Suporte a múltiplos bancos de dados
- Integração com DBeaver
- Variáveis de ambiente para configuração segura
- Tratamento de erros robusto

## Pré-requisitos

- Python 3.7+
- DBeaver instalado
- PowerShell
- Acesso a banco de dados PostgreSQL
- Arquivo `.env` com configurações


### 3. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```env
DBEAVER_PATH=C:\Program Files\DBeaver\dbeaver.exe
ACCESS_TOKEN=<seu_comando_powershell_para_gerar_token>
DATABASES=database1,database2,database3
```

#### Variáveis de Ambiente:

| Variável | Descrição | Exemplo |
|----------|-----------|---------|
| `DBEAVER_PATH` | Caminho completo para o executável do DBeaver | `C:\Program Files\DBeaver\dbeaver.exe` |
| `ACCESS_TOKEN` | Comando PowerShell que gera um token em formato JSON | `Invoke-RestMethod -Uri "..." -Method POST` |
| `DATABASES` | Lista de bancos de dados separados por vírgula | `prod_db,staging_db,dev_db` |

## Uso

Execute o script diretamente:

```bash
python main.py
```

Ou no PowerShell:

```powershell
python main.py
```

### Fluxo de Execução

1. Carrega as variáveis de ambiente do arquivo `.env`
2. Gera um token de acesso executando o comando do PowerShell
3. Desconecta todas as conexões existentes do DBeaver
4. Conecta ao DBeaver com cada banco de dados configurado, passando o token como senha
5. Aguarda 3 segundos entre cada operação para estabilidade

## Estrutura de Arquivos

```
postgres-connector/
├── main.py           # Script principal
├── .env                    # Configurações e credenciais (não versionado)
└── README.md              # Este arquivo
```


