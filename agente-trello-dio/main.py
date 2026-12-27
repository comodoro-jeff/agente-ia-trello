
import asyncio

from agente.agente import iniciar_sessao, conversar


async def main():
    print("=" * 50)
    print("       AGENTE DE GERENCIAMENTO DE TAREFAS")
    print("=" * 50)
    print("Digite 'sair' para encerrar.\n")

    await iniciar_sessao()

    while True:
        mensagem = input("Você: ").strip()

        if mensagem.casefold() in ["sair", "exit", "quit"]:
            print("Encerrando o agente. Até logo!")
            break

        if not mensagem:
            continue

        print()
        await conversar(mensagem)
        print()


if __name__ == "__main__":
    asyncio.run(main())
