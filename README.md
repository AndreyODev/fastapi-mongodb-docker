# FastAPI, MongoDB e Docker

API REST de filmes (CRUD) em FastAPI com MongoDB, organizada em camadas (rotas, serviços e repositórios), com um `docker-compose.yml` que sobe o MongoDB.

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| `POST` | `/movie` | Cadastra um filme |
| `GET` | `/movie` | Lista os filmes |
| `PUT` | `/movie/{movie_id}` | Atualiza um filme |
| `DELETE` | `/movie/{movie_id}` | Remove um filme |

Corpo do `POST` e do `PUT`:

```json
{
  "titulo": "Exemplo",
  "ano": 2024,
  "genero": "Drama",
  "diretor": "Nome do diretor"
}
```

O FastAPI também gera a documentação interativa em `/docs`.

## Estrutura

```text
app/
├── main.py                       # Instância do FastAPI (servidor) e registro das rotas
├── routes/rotas.py               # Endpoints
├── servicos/servicos.py          # Regras de negócio
├── repositories/repositories.py  # Acesso à coleção
├── schemas/movie.py              # Modelo Pydantic (Movie)
├── database/db.py                # Conexão MongoDB (banco cine-movie, coleção movies)
├── requisitos/requirements.txt   # Dependências (arquivo gerado com codificação UTF-16)
├── docker/
│   ├── docker-compose.yml        # MongoDB 7
│   └── Dockerfile                # Imagem nginx que copia o diretório (não usada pela API)
└── index.html                    # Página HTML vazia
```

## Como executar

Requer Python, Docker e Docker Compose.

1. Suba o MongoDB. O Compose publica o banco na porta `27018` do host, a mesma usada em `app/database/db.py`:

```bash
docker compose -f app/docker/docker-compose.yml up -d
```

2. Instale as dependências e inicie a API a partir da pasta `app/` (os imports são relativos a ela). O arquivo de requisitos contém, além do FastAPI, PyMongo e Uvicorn, várias bibliotecas adicionais do ambiente do autor:

```bash
cd app
python -m venv .venv
source .venv/bin/activate
pip install -r requisitos/requirements.txt
uvicorn main:servidor --reload
```

A API fica em `http://127.0.0.1:8000`. Note que a variável da aplicação se chama `servidor`, e não `app`.

## Observações

- O `Dockerfile` usa a imagem `nginx` e não participa da execução da API; o Compose só define o serviço do MongoDB.
- Não há testes automatizados nem licença no repositório.
