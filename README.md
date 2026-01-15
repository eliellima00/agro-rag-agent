# Minuto de Ouro

Este projeto tem o objetivo de gerar resumos táticos e objetivos para vendedores de uma empresa sementeira, para serem consumidos momentos antes de uma visita técnica a um cliente.

## Como Funciona

O projeto segue um fluxo de processamento de dados para gerar os resumos:

1.  **Ingestão de Dados**: As informações dos clientes são lidas de arquivos JSON localizados em `data/`.
2.  **Criação do Handbook**: Os dados JSON são transformados em um "Handbook" ou seja, um resumo do cliente em formato Markdown, contendo todo o histórico e informações relevantes.
3.  **Vetorização**: O Handbook em Markdown é dividido em seções, vetorizado usando o `text-embedding-3-small` da OpenAI e armazenado no [ChromaDB](https://www.trychroma.com/).
4.  **Geração do Resumo**: Para gerar um "Minuto de Ouro", o sistema recupera os dados vetorizados do cliente, monta um contexto e utiliza um modelo de linguagem da OpenAI (via LangChain) com um prompt especializado para criar o resumo final.

## Tecnologias Utilizadas

- **Python 3.12+**
- **[uv](https://github.com/astral-sh/uv)**: Para gerenciamento de pacotes e ambiente virtual.
- **[LangChain](https://python.langchain.com/)**: Para orquestração do modelo de linguagem.
- **[OpenAI](https://openai.com/)**: Para os modelos de embedding e geração de texto.
- **[ChromaDB](https://www.trychroma.com/)**: Como banco de dados vetorial para o RAG.

## Começando

Siga os passos abaixo para configurar e executar o projeto localmente.

### Pré-requisitos

- Python 3.12 ou superior.
- `uv` instalado. Você pode instalá-lo com `pip install uv`.
- Chaves de API para OpenAI e ChromaDB.

### Instalação

1.  **Clone o repositório:**

    ```bash
    git clone https://github.com/seu-usuario/minuta-ouro-mvp.git
    cd minuta-ouro-mvp
    ```

2.  **Crie o ambiente virtual e instale as dependências:**

    ```bash
    uv sync.
    ```

    Este comando já inicia o venv e instala as dependências listadas no `pyproject.toml`.

3.  **Configure as variáveis de ambiente:**
    - Crie um arquivo `.env` na raiz do projeto, copiando o exemplo de `.env.example`.
    - Preencha as seguintes variáveis com suas chaves:
      ```
      CHROMA_CLOUD_API_KEY="sua-chave-chroma"
      CHROMA_TENANT="seu-tenant-chroma"
      CHROMA_DATABASE="seu-database-chroma"
      OPENAI_API_KEY="sua-chave-openai"
      ```

### Rodando com Docker (Postgres + pgvector)

Você pode usar o Compose para subir um Postgres com a extensão `pgvector` e a aplicação:

1.  Copie o arquivo de exemplo para `.env` e ajuste as variáveis se necessário:

    ```bash
    cp .env.example .env
    ```

2.  Construa e rode os serviços:

    ```bash
    docker compose up --build
    ```

    - O serviço `db` usa a imagem `ankane/pgvector` e executa `docker/postgres/init.sql` para criar a extensão `vector`.
    - O serviço `app` irá executar `python -u src/main.py` por padrão. Ajuste o `docker-compose.yml` se quiser outro comportamento.

3.  Verifique a conexão: a variável `DATABASE_URL` no `.env` pode apontar para `postgresql+psycopg2://admin:admin@db:5432/minuto_ouro` (o host `db` é resolvido pelo Compose).

Se quiser entrar no container para depuração:

```bash
docker compose exec app bash
```

### Rodando migrações (Alembic)

Se você usa migrations com Alembic, rode as migrações dentro do container da aplicação:

```bash
docker compose exec app alembic upgrade head
```

### Exemplo de uso do pgvector

Depois que o Postgres estiver disponível com `pgvector` habilitado, você pode criar colunas do tipo `vector` e usá-las para armazenar embeddings:

```sql
ALTER TABLE my_vectors ADD COLUMN embedding vector(1536);
```

No Python, a biblioteca `pgvector` facilita a integração com SQLAlchemy.

      ```

## Uso

O `src/main.py` é o ponto de entrada da aplicação.

### 1. Ingestão de Dados

Para processar um arquivo JSON de um cliente e salvá-lo no ChromaDB, descomente a linha `ingestao_inicial()` no `main.py` e execute o arquivo:

```bash
uv run src/main.py
```

Isso irá ler o arquivo de dados setado na função `ingestao_inicial` no `main.py`, convertê-lo e fazer o upsert no banco de dados vetorial.

### 2. Gerar o Minuto de Ouro

Para gerar o resumo para um cliente específico:

1.  Certifique-se de que a linha `ingestao_inicial()` está comentada no `main.py`.
2.  Altere a variável `id_alvo` para o ID do cliente desejado (ex: `"cli-001"`).
3.  Execute o script:
    ```bash
    python src/main.py
    ```

O "Minuto de Ouro" gerado será impresso no console.

## Estrutura do Projeto

```
minuta-ouro/
├── data/                 # Arquivos JSON com dados dos clientes
├── src/
│   ├── agents/           # Agentes LangChain e prompts
│   ├── processors/       # Módulos de processamento (Markdown, Embeddings)
│   └── main.py           # Ponto de entrada da aplicação
├── .env.example          # Exemplo de arquivo de ambiente
├── pyproject.toml        # Dependências e configuração do projeto
└── README.md             # Este arquivo
```
