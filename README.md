# API de Produtos para E-commerce

## Descrição

Este projeto foi desenvolvido com o objetivo de implementar uma API REST para gerenciamento de produtos de um sistema de e-commerce utilizando FastAPI, SQLAlchemy e PostgreSQL.

A aplicação permite cadastrar, listar, consultar e remover produtos, aplicando conceitos de desenvolvimento backend, persistência de dados e testes automatizados.

---

## Tecnologias Utilizadas

* Python 3.14
* FastAPI
* SQLAlchemy
* PostgreSQL
* Docker
* Pytest
* Uvicorn
* Pydantic

---

## Estrutura do Projeto

```text
prova backend p2/
│
├── tests/
│   └── test_produtos.py
│
├── conftest.py
├── main.py
├── docker-compose.yml
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## Instalação

### 1. Criar ambiente virtual

```bash
python -m venv venv
```

### 2. Ativar ambiente virtual

Windows:

```bash
venv\Scripts\activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## Subindo os Bancos de Dados com Docker

O projeto utiliza dois bancos PostgreSQL:

* Banco de desenvolvimento: ecommerce
* Banco de testes: ecommerce_test

Para iniciar os containers:

```bash
docker compose up -d
```

Verificar se os containers estão em execução:

```bash
docker ps
```

Saída semelhante:

```text
CONTAINER ID   IMAGE         PORTS
xxxxxxxxxxxx   postgres:15   0.0.0.0:5434->5432/tcp
xxxxxxxxxxxx   postgres:15   0.0.0.0:5433->5432/tcp
```

Portas utilizadas:

| Banco          | Porta |
| -------------- | ----- |
| ecommerce      | 5434  |
| ecommerce_test | 5433  |

---

## Executando a API

Para iniciar a aplicação:

```bash
python -m uvicorn main:app --reload
```

A documentação interativa estará disponível em:

```text
http://127.0.0.1:8000/docs
```

---

## Endpoints Disponíveis

### Listar produtos

```http
GET /produtos
```

### Buscar produto por ID

```http
GET /produtos/{id}
```

### Criar produto

```http
POST /produtos
```

Exemplo:

```json
{
  "nome": "Mouse Gamer",
  "preco": 150.0,
  "estoque": 10,
  "ativo": true
}
```

### Remover produto

```http
DELETE /produtos/{id}
```

---

# Execução dos Testes

## Comando para executar os testes

Com o ambiente virtual ativado e os containers do PostgreSQL em execução:

```bash
pytest -v
```

---

## Saída Esperada

Ao executar os testes, o resultado esperado é semelhante ao seguinte:

```text
======================== test session starts ========================

collected 12 items

tests/test_produtos.py::test_listar_produtos_vazio PASSED
tests/test_produtos.py::test_criar_produto PASSED
tests/test_produtos.py::test_produto_aparece_na_listagem PASSED
tests/test_produtos.py::test_buscar_produto_por_id PASSED
tests/test_produtos.py::test_buscar_produto_inexistente PASSED
tests/test_produtos.py::test_deletar_produto PASSED
tests/test_produtos.py::test_deletar_e_confirmar_remocao PASSED
tests/test_produtos.py::test_deletar_produto_inexistente PASSED
tests/test_produtos.py::test_payloads_invalidos[payload0] PASSED
tests/test_produtos.py::test_payloads_invalidos[payload1] PASSED
tests/test_produtos.py::test_payloads_invalidos[payload2] PASSED
tests/test_produtos.py::test_banco_isolado PASSED

======================== 12 passed ========================
```

Também pode ser adicionada uma captura de tela da execução dos testes para demonstrar o funcionamento do projeto.

---

## Isolamento dos Testes

O projeto utiliza um banco de dados específico para testes chamado **ecommerce_test**, separado do banco utilizado pela aplicação principal.

No arquivo `conftest.py`, a dependência de acesso ao banco é sobrescrita para utilizar exclusivamente o banco de testes durante a execução do Pytest.

Além disso, antes de cada teste as tabelas são criadas utilizando:

```python
Base.metadata.create_all(bind=engine_test)
```

E ao final dos testes as tabelas são removidas utilizando:

```python
Base.metadata.drop_all(bind=engine_test)
```

Dessa forma, cada execução ocorre em um ambiente limpo, evitando que dados de um teste interfiram nos demais. Isso garante maior confiabilidade e repetibilidade dos resultados.

---

## Considerações Finais

Durante o desenvolvimento deste projeto foram aplicados conceitos estudados na disciplina, como criação de APIs REST, integração com banco de dados PostgreSQL, utilização do SQLAlchemy para persistência dos dados, conteinerização com Docker e testes automatizados com Pytest.

O projeto permitiu colocar em prática conhecimentos importantes para o desenvolvimento backend, simulando o gerenciamento de produtos de um sistema de e-commerce.
