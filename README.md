# PyCrud

Projeto de estudos de uma API CRUD em Python, organizado em camadas de entidades, controllers, services e repositories.

> **Status:** em desenvolvimento. A estrutura inicial do projeto está criada, mas a API ainda não possui um fluxo CRUD completo implementado.

## Tecnologias

- Python 3
- FastAPI
- Uvicorn
- Pydantic
- SQLModel
- PostgreSQL
- psycopg2

## Estrutura do projeto

```text
PyCrud/
├── config/                 # Configurações de banco de dados
│   └── db.py
├── controller/             # Controllers e endpoints da API
├── entity/                 # Entidades do domínio
├── repositories/           # Camada de acesso a dados
├── schemas/                # Schemas de entrada e saída
├── services/               # Regras de negócio
├── main.py                 # Ponto de entrada da aplicação
└── README.md
```

## Pré-requisitos

- Python 3.10 ou superior
- PostgreSQL 14 ou superior, caso a conexão com banco seja utilizada

## Instalação

Clone o repositório e entre na pasta do projeto:

```bash
git clone https://github.com/CassioPassosP/PyCrudAgency.git
cd PyCrud
```

Crie e ative um ambiente virtual:

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install fastapi uvicorn pydantic sqlmodel psycopg2-binary
```

## Configuração do banco

O arquivo `config/db.py` está preparado para conectar a um PostgreSQL local com os seguintes parâmetros:

```text
Banco: pyCrudAgency
Usuário: postgres
Host: localhost
Porta: 5432
```

Antes de utilizar essa conexão, crie o banco no PostgreSQL e ajuste as credenciais diretamente na configuração ou, preferencialmente, substitua-as por variáveis de ambiente. Nunca publique senhas reais no repositório.

Também existe uma configuração SQLite inicial em `entity/UserEntity.py`, usando o arquivo local `database.db`.

## Executando a aplicação

O ponto de entrada atual (`main.py`) ainda está vazio. Depois que a instância FastAPI for definida, a aplicação poderá ser iniciada com:

```bash
uvicorn main:app --reload
```

Por padrão, o servidor ficará disponível em:

- API: http://127.0.0.1:8000
- Documentação Swagger: http://127.0.0.1:8000/docs
- Documentação ReDoc: http://127.0.0.1:8000/redoc

## Recursos planejados

- CRUD de usuários
- CRUD de produtos
- CRUD de pedidos
- CRUD de transações
- Persistência em banco de dados
- Validação de dados com schemas
- Separação das regras de negócio na camada de services

## Próximos passos

1. Definir a aplicação FastAPI em `main.py`.
2. Registrar os routers/controllers.
3. Corrigir e completar os modelos e schemas.
4. Externalizar as credenciais do banco usando variáveis de ambiente.
5. Implementar repositories, services e operações CRUD.
6. Adicionar testes automatizados.

## Licença

Este projeto ainda não possui uma licença definida.