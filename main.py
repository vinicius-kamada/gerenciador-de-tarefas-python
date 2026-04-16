def mostrar_menu():
    print("\n=== GERENCIADOR DE TAREFAS ===")
    print("1 - Adicionar tarefa")
    print("2 - Ver tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")


def adicionar_tarefa(tarefas):
    tarefa = input("Digite a tarefa: ")
    tarefas.append(tarefa)
    print("✅ Tarefa adicionada!")


def listar_tarefas(tarefas):
    if not tarefas:
        print("📭 Nenhuma tarefa cadastrada.")
    else:
        print("\n📋 Lista de tarefas:")
        for i, tarefa in enumerate(tarefas):
            print(f"{i} - {tarefa}")


def remover_tarefa(tarefas):
    listar_tarefas(tarefas)
    indice = input("Digite o número da tarefa: ")

    if indice.isdigit():
        indice = int(indice)
        if 0 <= indice < len(tarefas):
            tarefas.pop(indice)
            print("🗑️ Tarefa removida!")
        else:
            print("❌ Índice inválido!")
    else:
        print("❌ Digite apenas números!")


def main():
    tarefas = []

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_tarefa(tarefas)

        elif opcao == "2":
            listar_tarefas(tarefas)

        elif opcao == "3":
            remover_tarefa(tarefas)

        elif opcao == "4":
            print("👋 Saindo...")
            break

        else:
            print("❌ Opção inválida!")


if __name__ == "__main__":
    main()