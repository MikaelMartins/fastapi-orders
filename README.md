# FastAPI Orders Management

Este é um projeto de API RESTful construído com FastAPI para gerenciamento de pedidos e usuários, incluindo autenticação com 
OAuth2 e JWT.

## Funcionalidades

- **Autenticação de Usuários**: Cadastro e login com JWT.
- **Gerenciamento de Pedidos**: Criar e listar pedidos (apenas administradores).
- **Banco de Dados**: SQLite com SQLAlchemy e Alembic para migrações.
- **Segurança**: Senhas criptografadas com bcrypt, tokens JWT.

## Tecnologias Utilizadas

- **FastAPI**: Framework web para APIs.
- **SQLAlchemy**: ORM para banco de dados.
- **Alembic**: Ferramenta de migração de banco de dados.
- **Pydantic**: Validação de dados.
- **PassLib**: Criptografia de senhas.
- **Python-Jose**: Manipulação de JWT.
- **Uvicorn**: Servidor ASGI.

## Instalação

1. Clone o repositório:
   ```bash
   git clone https://github.com/MikaelMartins/fastapi-orders.git
   cd fastapi-orders
   ```

2. Crie um ambiente virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # No Windows: venv\Scripts\activate
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure as variáveis de ambiente:
   Crie um arquivo `.env` na raiz do projeto com:
   ```
   SECRET_KEY=sua-chave-secreta-aqui
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

5. Execute as migrações do banco de dados:
   ```bash
   alembic upgrade head
   ```

## Executando a Aplicação

Para iniciar o servidor:
```bash
uvicorn main:app --reload
```

A API estará disponível em `http://127.0.0.1:8000`.

A documentação interativa (Swagger) pode ser acessada em `http://127.0.0.1:8000/docs`.

## Endpoints da API

### Autenticação

- **POST /auth/sign-up**: Cadastrar novo usuário.
  - Body: `UsuarioSchema` (nome, senha, email, active, admin)

- **POST /auth/login-form**: Fazer login (OAuth2).
  - Body: `LoginSchema` (email, senha)
  - Retorna token JWT.

### Pedidos

- **GET /orders/lista**: Listar todos os pedidos (apenas administradores).
  - Headers: `Authorization: Bearer <token>`

- **POST /orders/pedido**: Criar novo pedido.
  - Headers: `Authorization: Bearer <token>`
  - Body: `PedidoSchema` (userId)

## Estrutura do Projeto

- `main.py`: Ponto de entrada da aplicação.
- `models.py`: Definições dos modelos do banco de dados.
- `schemas.py`: Esquemas Pydantic para validação.
- `config.py`: Configurações e variáveis de ambiente.
- `dependencies.py`: Dependências compartilhadas (sessão DB, verificação de token).
- `auth_routes.py`: Rotas de autenticação.
- `orders_routes.py`: Rotas de pedidos.
- `alembic/`: Migrações do banco de dados.

## Contribuição

1. Faça um fork do projeto.
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`).
3. Commit suas mudanças (`git commit -am 'Adiciona nova feature'`).
4. Push para a branch (`git push origin feature/nova-feature`).
5. Abra um Pull Request.

## Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.
