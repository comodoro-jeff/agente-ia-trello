# 🤖 Agente de IA para Gerenciamento de Tarefas no Trello

**Python • Inteligência Artificial • Agentes de IA • Google ADK • Gemini • Integração com APIs**

Projeto desenvolvido como parte de um desafio da DIO, com o objetivo de construir um agente inteligente capaz de gerenciar tarefas em um quadro Trello por meio de interações em linguagem natural.

A solução utiliza Python, Google ADK e o modelo Gemini para interpretar solicitações do usuário e executar operações diretamente no Trello, automatizando a criação, consulta, atualização e remoção de tarefas.

---

## 🎯 Funcionalidades

- **Criação de tarefas:** cria cards no Trello com título, descrição e data de vencimento.
- **Consulta de tarefas:** lista as tarefas cadastradas e permite consultar tarefas por status.
- **Atualização de status:** movimenta cards entre as listas *A fazer*, *Em andamento* e *Concluído*.
- **Remoção de tarefas:** permite excluir cards, solicitando confirmação prévia ao usuário.
- **Interação em linguagem natural:** interpreta solicitações sem exigir comandos rígidos.
- **Prevenção de duplicidades:** verifica a existência de tarefas com títulos equivalentes antes de criar novos cards.
- **Normalização de entradas:** reconhece variações de escrita, acentuação e maiúsculas/minúsculas nos status de atualização.
- **Tratamento de exceções:** incorpora validações e tratamento de erros nas operações com o Trello.

---

## 🛠️ Tecnologias e Ferramentas

- **Python:** linguagem utilizada no desenvolvimento da aplicação.
- **Google ADK:** framework para construção e execução do agente de IA.
- **Google Gemini:** modelo de linguagem responsável pela interpretação das solicitações.
- **Py-Trello:** biblioteca utilizada para integração com a API do Trello.
- **Python-dotenv:** gerenciamento das variáveis de ambiente e credenciais.

---

## Estrutura do Projeto

```text
agente-ia-trello/
|
├── agente-ia-trello/
│     |
|     ├── agente/
│     |     |
|     |     ├── __init__.py
│     |     ├── agente.py
│     |     ├── configuracoes.py
│     |     └── ferramentas.py     
│     |
|     ├── main.py
|     ├── requirements.txt
|     ├── .env.exemplo
|     └── .gitignore
|
└── README.md
```

### Organização dos módulos

| Arquivo | Responsabilidade |
|---|---|
| `agente.py` | Configuração do agente, instruções, ferramentas e gerenciamento da sessão. |
| `configuracoes.py` | Carregamento das credenciais e conexão com o quadro Trello. |
| `ferramentas.py` | Implementação das operações de criação, consulta, atualização e remoção de tarefas. |
| `main.py` | Ponto de entrada da aplicação e interface de interação pelo terminal. |

---

## ⚙️ Instalação e Configuração

### 1. Pré-requisitos

- Python instalado.
- Conta no Google AI Studio com uma chave de API do Gemini.
- Conta no Trello.
- Quadro Trello configurado com as listas:
  - A fazer
  - Em andamento
  - Concluído

**Observação:** a configuração atual procura um quadro chamado `DIO`, portanto esse nome deve ser mantido ou ajustado no arquivo `agente/configuracoes.py`.

### 2. Clonar o repositório

```bash
git clone https://github.com/comodoro-jeff/agente-ia-trello.git
```

Entre na pasta do projeto:

```bash
cd agente-ia-trello
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar as credenciais

Crie uma cópia do arquivo `.env.exemplo`, com o nome `.env`, na raiz do projeto.

Preencha as variáveis com suas próprias credenciais:

```env
GOOGLE_API_KEY=sua_chave_google
TRELLO_API_KEY=sua_chave_trello
TRELLO_TOKEN=seu_token_trello
```

As credenciais são carregadas automaticamente pelo `python-dotenv`.

**Importante:** não compartilhe o arquivo `.env` nem publique suas credenciais no repositório.

---

## ▶️ Execução

Na raiz do projeto, execute:

```bash
python main.py
```

O agente estará disponível pelo terminal para receber solicitações em linguagem natural.

Para encerrar a aplicação:

```text
sair
```

---

## 💬 Exemplos de Interação

**Criação de tarefas**

```text
Você: Quero criar uma tarefa para estudar Python,
com vencimento em 30/12/2026.
```

**Consulta**

```text
Você: Liste todas as minhas tarefas.
```

**Consulta por status**

```text
Você: Quais tarefas estão em andamento?
```

**Atualização**

```text
Você: Mova a tarefa de estudar Python para Concluído.
```

**Remoção**

```text
Você: Quero remover a tarefa de estudar Python.
```

---

## 📚 Principais Conceitos

Agentes de Inteligência Artificial, Large Language Models (LLMs), Google ADK, Engenharia de Prompt, Integração com APIs REST, Automação de Processos, Python, Gerenciamento de Variáveis de Ambiente e Manipulação de Dados.

---

## 🎓 Contexto do Projeto

Projeto desenvolvido como parte de um desafio prático da DIO, explorando a construção de agentes de IA capazes de interagir com serviços externos e executar tarefas a partir de instruções em linguagem natural.
