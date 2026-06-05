# Roadmap de Desenvolvimento - 3 Projetos Escolhidos

## 📋 Visão Geral

Este documento detalha o plano de transformação de 3 aplicações CLI em projetos web/desktop completos com backend, banco de dados e frontend.

### Projetos Selecionados
1. **Gerenciador de Tarefas (Tasks Manager)**
2. **Sistema de ATM/Banco (Banking System)**
3. **Aplicativo de Compras (E-Commerce Lite)**

---

## 🎯 Projeto 1: Gerenciador de Tarefas (Tasks Manager)

### 1.1 Visão do Produto
- **MVP**: App para criar, listar, marcar como concluída e deletar tarefas
- **Público**: Usuários produtivos que querem organizar seu dia
- **Diferencial**: Sincronização em tempo real, categorias, prioridades, datas de vencimento

### 1.2 Arquitetura Proposta
```
tasks-app/
├── backend/
│   ├── app.py                   # FastAPI/Flask principal
│   ├── models/
│   │   └── task.py              # SQLAlchemy model
│   ├── schemas/
│   │   └── task_schema.py       # Pydantic schemas (validação)
│   ├── routes/
│   │   └── tasks.py             # Endpoints REST
│   ├── database.py              # Config SQLAlchemy
│   ├── requirements.txt
│   └── tests/
│       ├── test_tasks.py
│       └── test_models.py
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── TaskList.jsx
│   │   │   ├── TaskForm.jsx
│   │   │   └── TaskItem.jsx
│   │   ├── pages/
│   │   │   └── Home.jsx
│   │   ├── services/
│   │   │   └── api.js           # Chamadas HTTP
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
├── docker-compose.yml           # PostgreSQL + Backend
└── .env.example
```

### 1.3 Tech Stack Recomendado

| Camada | Tecnologia | Razão |
|--------|-----------|-------|
| **Backend** | FastAPI + SQLAlchemy | Rápido, seguro, excelente validação com Pydantic |
| **Banco** | PostgreSQL | Robusto, gratuito, escalável |
| **Frontend** | React + Vite | Performático, ecossistema rico |
| **HTTP Client** | Axios | Simples e poderoso |
| **UI** | Tailwind CSS | Prototipagem rápida |
| **Validação** | React Hook Form | Formulários eficientes |
| **Estado** | Zustand / Context API | Leve e suficiente para MVP |

### 1.4 Features por Fase

#### ⏱️ Fase 1 (Sprint 1-2): MVP Backend [3-4 semanas]
- [ ] Configurar FastAPI + SQLAlchemy + PostgreSQL
- [ ] Criar modelo `Task` (id, título, descrição, status, data_criacao, data_conclusao)
- [ ] Implementar endpoints REST:
  - `POST /tasks` - Criar tarefa
  - `GET /tasks` - Listar todas (com filtro por status)
  - `GET /tasks/{id}` - Obter uma tarefa
  - `PUT /tasks/{id}` - Atualizar tarefa
  - `DELETE /tasks/{id}` - Deletar tarefa
  - `PATCH /tasks/{id}/toggle` - Marcar como concluída/não concluída
- [ ] Adicionar autenticação básica (JWT)
- [ ] Escrever testes unitários e de integração
- [ ] Documentação Swagger automática (FastAPI)

#### ⏱️ Fase 2 (Sprint 3-4): MVP Frontend [2-3 semanas]
- [ ] Setup React + Vite + Tailwind
- [ ] Criar componentes:
  - `TaskForm` - Formulário para criar/editar
  - `TaskList` - Lista de tarefas com filtros
  - `TaskItem` - Card individual da tarefa
  - `DeleteModal` - Confirmação antes de deletar
- [ ] Integrar com API (Axios + tratamento de erros)
- [ ] Implementar estado local (Zustand ou Context)
- [ ] Estilo responsivo mobile-first
- [ ] Tratamento de loading/erro na UI

#### ⏱️ Fase 3 (Sprint 5): Features Adicionais [2-3 semanas]
- [ ] **Categorias**: Adicionar campo categoria à tarefa
  - Nova tabela `Category` no BD
  - Dropdown no formulário
- [ ] **Prioridades**: Alto, Médio, Baixo (visual com cores)
- [ ] **Datas de vencimento**: Datepicker no formulário
- [ ] **Busca/Filtro avançado**: Por status, categoria, data
- [ ] **Persistência local**: LocalStorage para sincronização offline

#### ⏱️ Fase 4 (Sprint 6+): Polimento e Deploy [1-2 semanas]
- [ ] Autenticação real (Login/Registro)
- [ ] Email de notificação para tarefas vencidas
- [ ] Paginação/Infinite scroll
- [ ] Dark mode
- [ ] Deploy em Heroku/Vercel
- [ ] CI/CD com GitHub Actions

### 1.5 Estrutura de Dados

```python
# models/task.py
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum
from datetime import datetime
import enum

class TaskStatus(enum.Enum):
    PENDENTE = "pendente"
    CONCLUIDA = "concluida"
    CANCELADA = "cancelada"

class Task(Base):
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True)
    titulo = Column(String(255), nullable=False)
    descricao = Column(String(1000))
    status = Column(Enum(TaskStatus), default=TaskStatus.PENDENTE)
    categoria = Column(String(50))  # Fase 3
    prioridade = Column(String(10))  # alto, medio, baixo
    data_vencimento = Column(DateTime)  # Fase 3
    data_criacao = Column(DateTime, default=datetime.utcnow)
    data_conclusao = Column(DateTime)
```

### 1.6 Endpoints API (Swagger)

```
POST   /api/tasks              - Criar tarefa
GET    /api/tasks              - Listar (query params: status, categoria)
GET    /api/tasks/{id}         - Obter tarefa
PUT    /api/tasks/{id}         - Atualizar tarefa
DELETE /api/tasks/{id}         - Deletar tarefa
PATCH  /api/tasks/{id}/toggle  - Alternar status
```

---

## 🏦 Projeto 2: Sistema de ATM/Banco (Banking System)

### 2.1 Visão do Produto
- **MVP**: Simulador de banco com contas, depósitos, saques, extrato
- **Público**: Educacional + hobby (gamification)
- **Diferencial**: Dashboard financeiro, histórico, transferências, múltiplas contas

### 2.2 Arquitetura Proposta

```
banking-app/
├── backend/
│   ├── app.py
│   ├── models/
│   │   ├── user.py              # Cliente/Usuário
│   │   ├── account.py           # Conta bancária
│   │   └── transaction.py       # Transações (saque, depósito, transferência)
│   ├── schemas/
│   │   ├── user_schema.py
│   │   ├── account_schema.py
│   │   └── transaction_schema.py
│   ├── routes/
│   │   ├── auth.py              # Login/Registro
│   │   ├── accounts.py          # Gerenciar contas
│   │   └── transactions.py      # Saques, depósitos, transferências
│   ├── services/
│   │   ├── account_service.py   # Lógica de negócio
│   │   └── transaction_service.py
│   ├── database.py
│   ├── requirements.txt
│   └── tests/
│       ├── test_auth.py
│       ├── test_transactions.py
│       └── test_balance.py
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── LoginForm.jsx
│   │   │   ├── RegisterForm.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── AccountList.jsx
│   │   │   ├── TransactionForm.jsx
│   │   │   ├── TransactionHistory.jsx
│   │   │   └── WithdrawModal.jsx
│   │   ├── pages/
│   │   │   ├── Auth.jsx
│   │   │   ├── Home.jsx
│   │   │   └── Account.jsx
│   │   ├── services/
│   │   │   └── bankApi.js
│   │   └── App.jsx
│   ├── package.json
│   └── vite.config.js
├── docker-compose.yml
└── .env.example
```

### 2.3 Tech Stack

| Camada | Tecnologia | Razão |
|--------|-----------|-------|
| **Backend** | FastAPI + SQLAlchemy | Robusto para lógica financeira |
| **Banco** | PostgreSQL | Integridade ACID é crítico |
| **Frontend** | React + Vite | UI responsiva e fluida |
| **Autenticação** | JWT + Refresh Tokens | Seguro e escalável |
| **Validação** | Pydantic (backend) + React Hook Form | Sincronizado |
| **UI** | Tailwind CSS + shadcn/ui | Componentes profissionais |
| **Gráficos** | Recharts | Visualizar extrato/gastos |

### 2.4 Features por Fase

#### ⏱️ Fase 1 (Sprint 1-2): Autenticação + Conta Básica [3-4 semanas]
- [ ] Modelo `User` (email, senha hash, nome, documento)
- [ ] Modelo `Account` (número, saldo, tipo de conta, data_abertura)
- [ ] Endpoints de autenticação:
  - `POST /auth/register` - Registro
  - `POST /auth/login` - Login com JWT
  - `POST /auth/logout` - Logout
  - `POST /auth/refresh` - Refresh token
- [ ] Endpoints de conta:
  - `GET /accounts` - Listar minhas contas
  - `GET /accounts/{id}` - Detalhes da conta
- [ ] Frontend de login/registro
- [ ] Dashboard básico com saldo

#### ⏱️ Fase 2 (Sprint 3-4): Transações (Saque/Depósito) [2-3 semanas]
- [ ] Modelo `Transaction` (id, tipo, valor, data, status, conta_id)
- [ ] Endpoints:
  - `POST /accounts/{id}/deposit` - Depositar
  - `POST /accounts/{id}/withdraw` - Sacar (com validação de saldo)
  - `GET /accounts/{id}/transactions` - Extrato
- [ ] Lógica de negócio:
  - Validação de saldo antes de saque
  - Registro de cada transação
  - Auditoria (quem, quando, quanto)
- [ ] Frontend:
  - Formulário de saque/depósito
  - Histórico de transações com paginação
  - Confirmação antes de processar

#### ⏱️ Fase 3 (Sprint 5): Transferências + Melhorias [2-3 semanas]
- [ ] Endpoint `POST /accounts/{id}/transfer` - Transferência entre contas
  - Suportar transferência entre usuários (por email/número conta)
  - Validação de saldo
  - Registro de transação bidirecional
- [ ] Gráfico de gastos (Recharts)
- [ ] Filtro por tipo de transação
- [ ] Notificações de transferência recebida

#### ⏱️ Fase 4 (Sprint 6+): Segurança + Deploy [1-2 semanas]
- [ ] 2FA (autenticação de dois fatores)
- [ ] Validação de CPF/documento
- [ ] Limite de transações por dia
- [ ] Bloqueio de conta após tentativas de login falhadas
- [ ] Rate limiting na API
- [ ] Deploy em Heroku + Vercel

### 2.5 Estrutura de Dados

```python
# models/user.py
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    nome = Column(String(255))
    documento = Column(String(11), unique=True)  # CPF
    senha_hash = Column(String(255))
    data_criacao = Column(DateTime, default=datetime.utcnow)
    ativo = Column(Boolean, default=True)

# models/account.py
class Account(Base):
    __tablename__ = "accounts"
    
    id = Column(Integer, primary_key=True)
    numero_conta = Column(String(20), unique=True)
    usuario_id = Column(Integer, ForeignKey("users.id"))
    saldo = Column(Float, default=0.0)
    tipo = Column(String(20))  # "corrente" ou "poupança"
    data_abertura = Column(DateTime, default=datetime.utcnow)
    ativo = Column(Boolean, default=True)

# models/transaction.py
class Transaction(Base):
    __tablename__ = "transactions"
    
    id = Column(Integer, primary_key=True)
    tipo = Column(String(20))  # "saque", "deposito", "transferencia"
    valor = Column(Float)
    conta_origem_id = Column(Integer, ForeignKey("accounts.id"))
    conta_destino_id = Column(Integer, ForeignKey("accounts.id"), nullable=True)
    data = Column(DateTime, default=datetime.utcnow)
    status = Column(String(20), default="concluida")
    observacao = Column(String(500))
```

### 2.6 Endpoints API

```
# Autenticação
POST   /api/auth/register    - Registrar novo usuário
POST   /api/auth/login       - Login (retorna JWT + refresh token)
POST   /api/auth/logout      - Logout
POST   /api/auth/refresh     - Refresh token

# Contas
GET    /api/accounts         - Listar minhas contas
GET    /api/accounts/{id}    - Detalhes da conta
POST   /api/accounts         - Criar nova conta

# Transações
POST   /api/accounts/{id}/deposit      - Depositar
POST   /api/accounts/{id}/withdraw     - Sacar
POST   /api/accounts/{id}/transfer     - Transferir
GET    /api/accounts/{id}/transactions - Extrato
```

---

## 🛍️ Projeto 3: Aplicativo de Compras (E-Commerce Lite)

### 3.1 Visão do Produto
- **MVP**: Catálogo de produtos, carrinho, checkout, histórico de pedidos
- **Público**: E-commerce educacional ou loja pequena
- **Diferencial**: Filtros por categoria/preço, wishlists, avaliações, recomendações

### 3.2 Arquitetura Proposta

```
ecommerce-app/
├── backend/
│   ├── app.py
│   ├── models/
│   │   ├── user.py
│   │   ├── product.py
│   │   ├── category.py
│   │   ├── cart.py
│   │   ├── order.py
│   │   ├── order_item.py
│   │   └── review.py
│   ├── schemas/
│   │   ├── product_schema.py
│   │   ├── cart_schema.py
│   │   ├── order_schema.py
│   │   └── review_schema.py
│   ├── routes/
│   │   ├── auth.py
│   │   ├── products.py
│   │   ├── cart.py
│   │   ├── orders.py
│   │   └── reviews.py
│   ├── services/
│   │   ├── product_service.py
│   │   ├── cart_service.py
│   │   ├── order_service.py
│   │   └── payment_service.py  # Integração com Stripe (futuro)
│   ├── database.py
│   ├── requirements.txt
│   └── tests/
│       ├── test_products.py
│       ├── test_cart.py
│       └── test_orders.py
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ProductCard.jsx
│   │   │   ├── ProductList.jsx
│   │   │   ├── ProductDetail.jsx
│   │   │   ├── Cart.jsx
│   │   │   ├── CartItem.jsx
│   │   │   ├── Checkout.jsx
│   │   │   ├── OrderHistory.jsx
│   │   │   ├── ReviewForm.jsx
│   │   │   ├── RatingStars.jsx
│   │   │   └── FilterSidebar.jsx
│   │   ├── pages/
│   │   │   ├── Home.jsx
│   │   │   ├── ProductsPage.jsx
│   │   │   ├── CartPage.jsx
│   │   │   ├── CheckoutPage.jsx
│   │   │   ├── OrdersPage.jsx
│   │   │   └── ProductDetail.jsx
│   │   ├── services/
│   │   │   └── shopApi.js
│   │   ├── context/
│   │   │   └── CartContext.jsx
│   │   └── App.jsx
│   ├── package.json
│   └── vite.config.js
├── docker-compose.yml
└── .env.example
```

### 3.3 Tech Stack

| Camada | Tecnologia | Razão |
|--------|-----------|-------|
| **Backend** | FastAPI + SQLAlchemy | Rápido e confiável |
| **Banco** | PostgreSQL | Relacionamentos complexos (produtos, pedidos) |
| **Frontend** | React + Vite | Performance e UX |
| **State** | Context API + useReducer | Carrinho global |
| **UI** | Tailwind CSS + Headless UI | Componentes customizáveis |
| **Imagens** | AWS S3 / Cloudinary | Otimização e cache |
| **Busca** | Elasticsearch (futuro) | Full-text search |
| **Pagamento** | Stripe API (futuro) | Seguro e confiável |

### 3.4 Features por Fase

#### ⏱️ Fase 1 (Sprint 1-2): Catálogo Básico [3-4 semanas]
- [ ] Modelos:
  - `Product` (id, nome, descrição, preço, imagem, categoria, estoque)
  - `Category` (id, nome, slug)
- [ ] Endpoints:
  - `GET /products` - Listar produtos (com paginação)
  - `GET /products/{id}` - Detalhes do produto
  - `GET /categories` - Listar categorias
  - `GET /products?category={id}&min_price={}&max_price={}` - Filtros
- [ ] Frontend:
  - Grid de produtos com imagem, nome, preço
  - Página de detalhes do produto
  - Filtros por categoria e preço
  - Busca por nome

#### ⏱️ Fase 2 (Sprint 3-4): Carrinho + Autenticação [2-3 semanas]
- [ ] Autenticação (registrar, login)
- [ ] Modelo `Cart` (usuario_id, items, data_criacao)
- [ ] Endpoints:
  - `POST /cart/items` - Adicionar ao carrinho
  - `GET /cart` - Ver carrinho
  - `PUT /cart/items/{item_id}` - Atualizar quantidade
  - `DELETE /cart/items/{item_id}` - Remover do carrinho
  - `DELETE /cart` - Limpar carrinho
- [ ] Frontend:
  - Componente de carrinho (sidebar ou modal)
  - Atualizar quantidade
  - Cálculo de total
  - Ícone de carrinho com badge de quantidade

#### ⏱️ Fase 3 (Sprint 5): Checkout + Pedidos [2-3 semanas]
- [ ] Modelos:
  - `Order` (id, usuario_id, items, status, total, data)
  - `OrderItem` (id, order_id, product_id, quantidade, preço_unitário)
- [ ] Endpoints:
  - `POST /orders` - Criar pedido a partir do carrinho
  - `GET /orders` - Meus pedidos
  - `GET /orders/{id}` - Detalhes do pedido
- [ ] Frontend:
  - Página de checkout
  - Formulário de endereço
  - Resumo do pedido
  - Confirmação de compra
  - Histórico de pedidos

#### ⏱️ Fase 4 (Sprint 6): Avaliações + Wishlist [1-2 semanas]
- [ ] Modelo `Review` (id, produto_id, usuario_id, rating, comentario, data)
- [ ] Endpoint `POST /products/{id}/reviews` - Adicionar avaliação
- [ ] Endpoint `GET /products/{id}/reviews` - Listar avaliações
- [ ] Modelo `Wishlist` (usuario_id, produtos[])
- [ ] Endpoints:
  - `POST /wishlist` - Adicionar à lista de desejos
  - `GET /wishlist` - Minha lista
  - `DELETE /wishlist/{product_id}` - Remover
- [ ] Frontend:
  - Formulário de avaliação
  - Exibição de ratings com estrelas
  - Botão "Adicionar à lista de desejos"

#### ⏱️ Fase 5 (Sprint 7+): Pagamento + Deploy [2-3 semanas]
- [ ] Integração com Stripe:
  - Endpoint `POST /checkout/create-payment-intent`
  - Componente de Stripe no frontend
  - Webhooks para confirmar pagamento
- [ ] Email de confirmação de pedido
- [ ] Integração com sistema de envio (simulado)
- [ ] Dashboard de vendas (admin)
- [ ] Deploy em Heroku + Vercel

### 3.5 Estrutura de Dados

```python
# models/product.py
class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True)
    nome = Column(String(255), nullable=False)
    descricao = Column(String(2000))
    preco = Column(Float, nullable=False)
    imagem_url = Column(String(500))
    categoria_id = Column(Integer, ForeignKey("categories.id"))
    estoque = Column(Integer, default=0)
    sku = Column(String(50), unique=True)
    data_criacao = Column(DateTime, default=datetime.utcnow)
    ativo = Column(Boolean, default=True)

# models/order.py
class Order(Base):
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True)
    numero_pedido = Column(String(50), unique=True)
    usuario_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String(20))  # "pendente", "pagado", "enviado", "entregue"
    total = Column(Float)
    endereco = Column(String(500))
    data_pedido = Column(DateTime, default=datetime.utcnow)
    data_envio = Column(DateTime, nullable=True)

# models/order_item.py
class OrderItem(Base):
    __tablename__ = "order_items"
    
    id = Column(Integer, primary_key=True)
    pedido_id = Column(Integer, ForeignKey("orders.id"))
    produto_id = Column(Integer, ForeignKey("products.id"))
    quantidade = Column(Integer)
    preco_unitario = Column(Float)

# models/review.py
class Review(Base):
    __tablename__ = "reviews"
    
    id = Column(Integer, primary_key=True)
    produto_id = Column(Integer, ForeignKey("products.id"))
    usuario_id = Column(Integer, ForeignKey("users.id"))
    rating = Column(Integer)  # 1-5
    comentario = Column(String(1000))
    data = Column(DateTime, default=datetime.utcnow)
```

### 3.6 Endpoints API

```
# Produtos
GET    /api/products              - Listar (paginação, filtros)
GET    /api/products/{id}         - Detalhes
GET    /api/categories            - Listar categorias

# Carrinho
GET    /api/cart                  - Ver carrinho
POST   /api/cart/items            - Adicionar item
PUT    /api/cart/items/{item_id}  - Atualizar quantidade
DELETE /api/cart/items/{item_id}  - Remover item

# Pedidos
POST   /api/orders                - Criar pedido
GET    /api/orders                - Meus pedidos
GET    /api/orders/{id}           - Detalhes do pedido

# Avaliações
GET    /api/products/{id}/reviews - Listar avaliações
POST   /api/products/{id}/reviews - Criar avaliação

# Wishlist
GET    /api/wishlist              - Minha lista
POST   /api/wishlist              - Adicionar
DELETE /api/wishlist/{product_id} - Remover
```

---

## 📊 Tabela Comparativa de Esforço

| Projeto | Backend | Frontend | Testes | Deploy | **Total Estimado** |
|---------|---------|----------|--------|--------|-------------------|
| **Tasks Manager** | 2-3 sem | 2-3 sem | 1 sem | 0.5 sem | **6-7.5 semanas** |
| **Banking System** | 3-4 sem | 3-4 sem | 2 sem | 1 sem | **9-11 semanas** |
| **E-Commerce** | 4-5 sem | 4-5 sem | 2 sem | 1 sem | **11-13 semanas** |

---

## 🔧 Checklist de Setup Inicial

### Para Todos os Projetos
- [ ] Criar repositório GitHub
- [ ] Setup Docker (PostgreSQL + Backend container)
- [ ] Criar `.env.example` com variáveis
- [ ] Configurar pre-commit hooks (black, flake8, prettier)
- [ ] Setup CI/CD com GitHub Actions
- [ ] Criar projeto no GitHub Projects para rastreamento

### Backend (Python/FastAPI)
- [ ] Criar venv: `python -m venv venv`
- [ ] Instalar dependências: `pip install fastapi sqlalchemy psycopg2-binary pydantic pytest uvicorn`
- [ ] Setup do banco: migration scripts (Alembic)
- [ ] Configurar CORS
- [ ] Documentação Swagger (automática com FastAPI)

### Frontend (React + Vite)
- [ ] Setup: `npm create vite@latest . -- --template react`
- [ ] Instalar dependências: `npm install axios tailwindcss react-router-dom`
- [ ] Configurar proxy para API (vite.config.js)
- [ ] Setup ESLint + Prettier
- [ ] Ambiente de desenvolvimento com hot reload

---

## 🚀 Sequência Recomendada de Início

1. **Semana 1**: Escolher 1 projeto, setup GitHub + Docker + estrutura base
2. **Semana 2**: Implementar autenticação no backend
3. **Semana 3**: Primeiros endpoints + testes unitários
4. **Semana 4**: Interface básica no frontend + integração com API
5. **Semana 5+**: Features adicionais, polimento, deploy

---

## 📚 Recursos Úteis

### Documentação
- [FastAPI Docs](https://fastapi.tiangolo.com)
- [React Docs](https://react.dev)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org)
- [Tailwind CSS](https://tailwindcss.com)
- [Vite Docs](https://vitejs.dev)

### Tutoriais
- FastAPI + React: https://github.com/tiangolo/full-stack-fastapi-postgresql
- Stripe Integration: https://stripe.com/docs/payments/checkout
- Docker Compose: https://docs.docker.com/compose/

### Tools
- **API Testing**: Postman, Insomnia
- **DB Management**: DBeaver, pgAdmin
- **Frontend Dev**: React DevTools, Redux DevTools
- **Deployment**: Heroku, Vercel, DigitalOcean

---

## 📝 Próximas Ações

1. Escolher qual projeto começar primeiro (recomendo **Tasks Manager** por ser mais simples)
2. Criar repositório GitHub
3. Executar setup inicial (venv, dependências, estrutura de pastas)
4. Criar primeira migração do banco de dados
5. Implementar autenticação JWT básica

Pronto para começar? Qual projeto deseja iniciar primeiro? 🚀
