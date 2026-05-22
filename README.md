# LibraryAPI
API REST para gerenciamento de biblioteca, desenvolvida com **Django REST Framework**.  
Permite o cadastro de usuários e livros, controle de empréstimos e geração de relatórios.
--

## Tecnologias

- Python 3.10+
- Django 6.0
- Django REST Framework 3.17
- SQLite
- django-filter
- validate-docbr
- python-dotenv

---

## Instalação e execução

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/LibraryAPI.git
cd LibraryAPI
```

### 2. Crie e ative o ambiente virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto com base no exemplo abaixo:

```env
SECRET_KEY=sua-chave-secreta-aqui
```

### 5. Execute as migrations

```bash
python manage.py migrate
```

### 6. Inicie o servidor

```bash
python manage.py runserver
```

## Endpoints

### Usuários — `/usuario/`

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/usuario/` | Lista de usuários |
| POST | `/usuario/` | Cadastra um novo usuário |
| GET | `/usuario/{id}/` | Busca usuário por ID |
| PATCH | `/usuario/{id}/` | Atualiza dados do usuário |
| DELETE | `/usuario/{id}/` | Remove usuário (somente sem empréstimo ativo) |

Filtros disponíveis: `?id=` `?email=`

**Exemplo de body (POST):**
```json
{
  "nome": "Tales Silva",
  "email": "tales@email.com",
  "cpf": "123.456.789-09",
  "telefone": "85 99999-9999",
  "data_nascimento": "2000-01-15"
}
```

---

### Livros — `/livro/`

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/livro/` | Lista todos os livros |
| POST | `/livro/` | Cadastra um novo livro |
| GET | `/livro/{id}/` | Busca livro por ID |
| PATCH | `/livro/{id}/` | Atualiza dados do livro |
| DELETE | `/livro/{id}/` | Remove livro (somente se não estiver emprestado) |

Filtros disponíveis: `?id=` `?isbn=`

**Exemplo de body (POST):**
```json
{
  "titulo": "O Senhor dos Anéis",
  "autor": "J.R.R. Tolkien",
  "isbn": "9788533613379",
  "categoria": "Fa",
  "ano_publicacao": "1954-07-29",
  "quantidade_estoque": 3
}
```

**Categorias disponíveis:**

| Código | Categoria |
|--------|-----------|
| `##` | Não Identificado |
| `Ro` | Romance |
| `Po` | Poesia |
| `Te` | Teatro |
| `Fi` | Ficção |
| `Ci` | Científica |
| `Fa` | Fantasia |
| `Su` | Suspense |
| `Bi` | Biografia |

---

### Empréstimos — `/emprestimo/`

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/emprestimo/` | Lista todos os empréstimos |
| POST | `/emprestimo/` | Registra um novo empréstimo |
| DELETE | `/emprestimo/{id}/` | Remove empréstimo (somente se devolvido) |
| POST | `/emprestimo/{id}/devolver/` | Registra a devolução de um livro |
| GET | `/emprestimo/ativos/` | Lista empréstimos não devolvidos |
| GET | `/emprestimo/em_atraso/` | Lista empréstimos com prazo vencido |
| GET | `/emprestimo/historico/?usuario_id={id}` | Histórico de empréstimos de um usuário |

**Exemplo de body (POST):**
```json
{
  "usuario": 1,
  "livro": 2
}
```

**Regras de negócio:**
- Um livro emprestado não pode ser solicitado por outro usuário até ser devolvido
- Ao emprestar, o estoque é decrementado; ao devolver, é incrementado
- O prazo padrão de devolução é de 30 dias

---

### Relatórios — `/relatorio/`

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/relatorio/` | Retorna os 3 relatórios consolidados |

**Resposta:**
```json
{
  "top_livros": [...],
  "usuarios_atrasados": [...],
  "emprestimos_por_mes": [...]
}
```

- `top_livros` — top 5 livros mais emprestados
- `usuarios_atrasados` — usuários com empréstimos em atraso
- `emprestimos_por_mes` — quantidade de empréstimos nos últimos 6 meses

---

## Tratamento de erros

| Status | Situação |
|--------|----------|
| 400 | Requisição inválida (regra de negócio violada) |
| 404 | Recurso não encontrado |
| 422 | Dados inválidos (validação de campos) |
| 500 | Erro interno no servidor |

---

## Estrutura do projeto

```
LibraryAPI/
├── app/
│   ├── models/
│   │   ├── usuario_models.py
│   │   ├── livro_models.py
│   │   └── emprestimo_models.py
│   ├── schemas/
│   │   ├── usuario_serializer.py
│   │   ├── livro_serializer.py
│   │   ├── emprestimo_serializer.py
│   │   └── validators/
│   │       ├── usuario_validator.py
│   │       └── livro_validator.py
│   ├── views/
│   │   ├── usuario_views.py
│   │   ├── livro_views.py
│   │   ├── emprestimo_views.py
│   │   └── relatorio_views.py
│   ├── services/
│   │   └── emprestimo_services.py
│   ├── migrations/
│   ├── exception_handler.py
│   └── admin.py
├── setup/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── .env
```