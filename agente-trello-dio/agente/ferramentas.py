
import unicodedata
from datetime import datetime, time, timezone

from agente.configuracoes import (
    lista_a_fazer,
    lista_em_andamento,
    lista_concluido,
    listas
)


def normalizar_texto(texto):
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(
        c for c in texto
        if not unicodedata.combining(c)
    )
    return " ".join(texto.casefold().split())


def normalizar_titulo(texto):
    return normalizar_texto(texto)


def criar_tarefa(titulo: str, descricao: str, data_vencimento: str):
    try:
        if not titulo or not titulo.strip():
            return "Erro: o título da tarefa é obrigatório."

        if not descricao or not descricao.strip():
            return "Erro: a descrição da tarefa é obrigatória."

        titulo_limpo = titulo.strip()
        titulo_normalizado = normalizar_titulo(titulo_limpo)

        for lista in listas:
            for card in lista.list_cards():
                if normalizar_titulo(card.name) == titulo_normalizado:
                    return (
                        "Tarefa não criada: já existe uma tarefa "
                        "com esse título no quadro.\n"
                        f"Título existente: {card.name}\n"
                        f"Lista: {lista.name}\n"
                        f"ID: {card.id}"
                    )

        data = datetime.strptime(
            data_vencimento, "%d/%m/%Y"
        ).date()

        vencimento = datetime.combine(
            data, time(12, 0), tzinfo=timezone.utc
        )

        card = lista_a_fazer.add_card(
            name=titulo_limpo,
            desc=descricao.strip(),
            due=vencimento.isoformat()
        )

        return (
            f"Tarefa criada com sucesso!\n"
            f"Título: {card.name}\n"
            f"Lista: A fazer\n"
            f"Vencimento: {data.strftime('%d/%m/%Y')}\n"
            f"ID: {card.id}"
        )

    except ValueError:
        return "Erro: informe a data no formato DD/MM/AAAA."

    except Exception as erro:
        return f"Erro ao criar tarefa: {str(erro)}"


def listar_tarefas(status=None):
    try:
        resultado = []

        for lista in listas:
            if status and normalizar_texto(lista.name) != normalizar_texto(status):
                continue

            for card in lista.list_cards():

                if card.due:
                    vencimento = datetime.fromisoformat(
                        card.due.replace("Z", "+00:00")
                    ).strftime("%d/%m/%Y")
                else:
                    vencimento = "Não definido"

                resultado.append(
                    f"Título: {card.name}\n"
                    f"Descrição: {card.description}\n"
                    f"Status: {lista.name}\n"
                    f"Vencimento: {vencimento}\n"
                    f"ID: {card.id}"
                )

        if not resultado:
            return "Nenhuma tarefa encontrada."

        return (
            f"TAREFAS ENCONTRADAS: {len(resultado)}\n\n"
            + "\n----------------------------------------\n".join(resultado)
        )

    except Exception as erro:
        return f"Erro ao listar tarefas: {str(erro)}"


def identificar_status(status):
    mapa = {
        "a fazer": lista_a_fazer,
        "afazer": lista_a_fazer,
        "pendente": lista_a_fazer,
        "em andamento": lista_em_andamento,
        "andamento": lista_em_andamento,
        "em progresso": lista_em_andamento,
        "concluido": lista_concluido,
        "concluida": lista_concluido,
        "finalizado": lista_concluido,
        "finalizada": lista_concluido
    }

    return mapa.get(normalizar_texto(status))


def atualizar_status_tarefa(identificador_tarefa: str, novo_status: str):
    try:
        lista_destino = identificar_status(novo_status)

        if lista_destino is None:
            return "Erro: status inválido."

        correspondencias = []

        for lista in listas:
            for card in lista.list_cards():
                if (
                    card.id == identificador_tarefa
                    or normalizar_titulo(card.name)
                    == normalizar_titulo(identificador_tarefa)
                ):
                    correspondencias.append(card)

        if not correspondencias:
            return "Erro: tarefa não encontrada."

        if len(correspondencias) > 1:
            return (
                "Existem tarefas com esse título. "
                "Informe o ID para identificar a tarefa correta."
            )

        card = correspondencias[0]
        card.change_list(lista_destino.id)

        return (
            f"Tarefa atualizada com sucesso!\n"
            f"Título: {card.name}\n"
            f"Novo status: {lista_destino.name}\n"
            f"ID: {card.id}"
        )

    except Exception as erro:
        return f"Erro ao atualizar tarefa: {str(erro)}"


def remover_tarefa(identificador_tarefa: str):
    try:
        correspondencias = []

        for lista in listas:
            for card in lista.list_cards():
                if (
                    card.id == identificador_tarefa
                    or normalizar_titulo(card.name)
                    == normalizar_titulo(identificador_tarefa)
                ):
                    correspondencias.append(card)

        if not correspondencias:
            return "Erro: tarefa não encontrada."

        if len(correspondencias) > 1:
            return (
                "Existem tarefas com esse título. "
                "Informe o ID para identificar a tarefa correta."
            )

        card = correspondencias[0]
        titulo = card.name
        card_id = card.id
        card.delete()

        return (
            f"Tarefa removida com sucesso!\n"
            f"Título: {titulo}\n"
            f"ID: {card_id}"
        )

    except Exception as erro:
        return f"Erro ao remover tarefa: {str(erro)}"
