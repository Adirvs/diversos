# Práticas Python - Estrutura Modularizada

## 📁 Estrutura do Projeto

```
práticas/
├── practice.py              # Arquivo original (arquivado)
├── README.md                # Este arquivo
├── examples/                # Exemplos e demonstrações
│   ├── __init__.py
│   └── dicts.py             # Exemplos com dicionários
├── utils/                   # Utilitários reutilizáveis
│   ├── __init__.py
│   └── validation.py        # Validadores e conversores
├── cli/                     # Ferramentas CLI
│   ├── __init__.py
│   ├── health.py            # IMC, média, bem-estar
│   ├── finance.py           # Orçamento, empréstimo, pedágio
│   └── time_access.py       # Controle de acesso, temperatura
├── apps/                    # Aplicações independentes
│   ├── __init__.py
│   ├── tasks_manager.py     # ⭐ Gerenciador de tarefas (PROJETO 1)
│   ├── atm.py               # ⭐ Simulador de ATM/Caixa (PROJETO 2)
│   ├── shopping.py          # ⭐ Lista de compras (PROJETO 3)
│   ├── grades.py            # Gerenciador de notas
│   └── volunteers.py        # Cadastro de voluntários
├── games/                   # Jogos educacionais
│   ├── __init__.py
│   └── games.py             # Pedra-papel-tesoura, adivinhação
├── tools/                   # Ferramentas especializadas
│   ├── __init__.py
│   └── password_gen.py      # Gerador de senhas
└── lib/                     # Bibliotecas de domínio
    ├── __init__.py
    └── bookstore.py         # Estoque de livraria
```

## 🎯 Usando os Módulos

### Exemplo 1: Executar o Gerenciador de Tarefas
```bash
python -m apps.tasks_manager
```

### Exemplo 2: Importar e usar funções de validação
```python
from utils.validation import contar_vogais, validar_cpf

print(contar_vogais("Python"))  # 1
print(validar_cpf("12345678901"))  # CPF válido.
```

### Exemplo 3: Usar a biblioteca de estoque
```python
from lib.bookstore import EstoqueLibraria

estoque = EstoqueLibraria()
livros_disponiveis = estoque.listar_disponiveis()
print([l.nome for l in livros_disponiveis])
```

### Exemplo 4: Gerar senha segura
```python
from tools.password_gen import GeradorSenha

senha = GeradorSenha.gerar_senha(16)
forca, msg = GeradorSenha.validar_forca(senha)
print(f"Força: {forca}")
```

## 📊 Mapeamento de Funções Originais

### Dicionários (examples/dicts.py)
- `principal()` → `exemplo_completo()`
- Contagem de palavras integrada

### Validadores (utils/validation.py)
- `contador_de_caracteres()`
- `contar_vogais()`
- `identificador_de_palavras_longas()`
- `validar_cpf()`
- `conversor_de_telefone()`

### Saúde (cli/health.py)
- `calculo_do_imc()` → função pura + interface CLI
- `calculo_de_media()` → função pura + interface CLI

### Finanças (cli/finance.py)
- `controle_orcamento()` → função pura + interface CLI
- `aprovacao_emprestimo()` → função pura
- `calculo_pedagio()` → função pura

### Acesso & Tempo (cli/time_access.py)
- `acesso_ao_escritorio()` → função pura
- `alerta_temperatura()` → função pura
- `contador_de_segundos()` → `gerar_contagem_regressiva()`

### Tarefas (apps/tasks_manager.py) ⭐
- Classe `TaskManager` com métodos CRUD
- Interface CLI refatorada com menu

### ATM (apps/atm.py) ⭐
- Classe `ATM` com lógica de decomposição de cédulas
- Validação de entrada centralizada

### Shopping (apps/shopping.py) ⭐
- Classe `ListaDeCompras` com verificação de estoque
- Separação clara entre lógica e I/O

### Grades (apps/grades.py)
- Classe `GerenciadorNotas`
- Cálculo de média, máxima, mínima

### Voluntários (apps/volunteers.py)
- Classe `CadastroVoluntarios`
- Operações CRUD simples

### Livraria (lib/bookstore.py)
- Classes `Livro` e `EstoqueLibraria`
- Filtragem de disponíveis

### Senha (tools/password_gen.py)
- Classe `GeradorSenha`
- Validação de força

### Jogos (games/games.py)
- Classe `PedraPapelTesoura` com placar
- Classe `AdivinhacaoNumero` com histórico

## ✅ Benefícios da Modularização

- **Reutilizabilidade**: Funções agora são puras e testáveis
- **Importabilidade**: Use `from apps.atm import ATM` em seus projetos
- **Clareza**: Cada módulo tem responsabilidade única
- **Manutenibilidade**: Código organizado e documentado
- **Testabilidade**: Lógica separada de I/O facilita testes unitários
- **Escalabilidade**: Base sólida para evoluir para projetos maiores

## 🚀 Próximos Passos

Os 3 projetos escolhidos para evolução:
1. **Gerenciador de Tarefas** → Web app com sincronização
2. **ATM/Banco** → Sistema financeiro com contas e autenticação
3. **Shopping** → E-commerce com catálogo e carrinho

Veja o arquivo `ROADMAP_3_PROJETOS.md` para o plano detalhado.
