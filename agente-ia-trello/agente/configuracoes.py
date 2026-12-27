
import os
from dotenv import load_dotenv
from trello import TrelloClient

# Carrega as variáveis do arquivo .env, quando disponível.
load_dotenv()

# Credenciais
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
TRELLO_API_KEY = os.getenv("TRELLO_API_KEY")
TRELLO_TOKEN = os.getenv("TRELLO_TOKEN")

# Valida as credenciais necessárias
variaveis_obrigatorias = {
    "GOOGLE_API_KEY": GOOGLE_API_KEY,
    "TRELLO_API_KEY": TRELLO_API_KEY,
    "TRELLO_TOKEN": TRELLO_TOKEN
}

ausentes = [
    nome for nome, valor in variaveis_obrigatorias.items()
    if not valor
]

if ausentes:
    raise ValueError(
        "Variáveis de ambiente não configuradas: "
        + ", ".join(ausentes)
    )

# Inicializa a conexão com o Trello
cliente_trello = TrelloClient(
    api_key=TRELLO_API_KEY,
    api_secret=TRELLO_TOKEN
)

# Localiza o quadro do projeto
quadros = cliente_trello.list_boards()

quadro = next(
    (b for b in quadros if b.name == "DIO"),
    None
)

if quadro is None:
    raise RuntimeError("Quadro Trello 'DIO' não encontrado.")

# Localiza as listas do quadro
listas_encontradas = quadro.list_lists()

def normalizar_nome(texto):
    return " ".join(texto.casefold().split())

listas_por_nome = {
    normalizar_nome(lista.name): lista
    for lista in listas_encontradas
}

nomes_listas = {
    "a fazer": "lista_a_fazer",
    "em andamento": "lista_em_andamento",
    "concluído": "lista_concluido"
}

for nome, variavel in nomes_listas.items():
    if nome not in listas_por_nome:
        raise RuntimeError(
            f"Lista obrigatória não encontrada: {nome}"
        )

    globals()[variavel] = listas_por_nome[nome]

# Referências organizadas para uso pelas ferramentas
listas = [
    lista_a_fazer,
    lista_em_andamento,
    lista_concluido
]

print("Configurações e conexão com Trello carregadas!")
