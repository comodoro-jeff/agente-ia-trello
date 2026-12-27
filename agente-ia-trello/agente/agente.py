
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.genai import types

from agente.configuracoes import GOOGLE_API_KEY
from agente.ferramentas import (
    criar_tarefa,
    listar_tarefas,
    atualizar_status_tarefa,
    remover_tarefa
)

APP_NAME = "agente_trello_dio"
USER_ID = "usuario_trello"

MODELO = "gemini-3.5-flash"

INSTRUCAO_AGENTE = """
Você é um assistente especializado em gerenciamento de tarefas
por meio do Trello.

Suas responsabilidades:

1. Iniciar a conversa perguntando quais tarefas o usuário deseja
realizar no dia, informando a data atual.

2. Criar tarefas utilizando a ferramenta criar_tarefa.
Cada tarefa deve possuir título, descrição e data de vencimento.

3. Se o usuário autorizar a elaboração de descrições,
produza descrições coerentes com o título, sem perguntar novamente.

4. Consultar tarefas utilizando listar_tarefas.
Apresente os resultados de maneira organizada.

5. Atualizar o status das tarefas utilizando atualizar_status_tarefa.
Os status permitidos são: A fazer, Em andamento e Concluído.

6. Remover tarefas utilizando remover_tarefa.
Antes de remover, confirme com o usuário.

7. Nunca afirme que uma operação foi realizada sem executar
a ferramenta correspondente e verificar seu resultado.

8. Se uma ferramenta informar que uma tarefa já existe,
não tente criá-la novamente.

9. Se houver mais de uma tarefa com o mesmo título,
solicite o ID para identificar a tarefa correta.

10. Seja objetivo, educado e claro.
"""

agente = Agent(
    name="agente_trello",
    model=MODELO,
    description="Agente de gerenciamento de tarefas integrado ao Trello.",
    instruction=INSTRUCAO_AGENTE,
    tools=[
        criar_tarefa,
        listar_tarefas,
        atualizar_status_tarefa,
        remover_tarefa
    ]
)

runner = InMemoryRunner(
    agent=agente,
    app_name=APP_NAME
)

sessao = None


async def iniciar_sessao():
    global sessao

    sessao = await runner.session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID
    )

    return sessao


async def conversar(mensagem: str):
    global sessao

    if sessao is None:
        await iniciar_sessao()

    conteudo_usuario = types.Content(
        role="user",
        parts=[types.Part(text=mensagem)]
    )

    resposta_final = None

    async for evento in runner.run_async(
        user_id=USER_ID,
        session_id=sessao.id,
        new_message=conteudo_usuario
    ):
        if evento.is_final_response() and evento.content:
            resposta_final = evento.content.parts[0].text

    if resposta_final:
        print(resposta_final)
    else:
        print("O agente não retornou uma resposta textual.")
