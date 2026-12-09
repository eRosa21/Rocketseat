def add_tarefa(lista_tarefas, nome_tarefa,descricao_tarefa, completada):
    tarefa = {"nome": nome_tarefa, "descrição": descricao_tarefa, "completada": False,}
    lista_tarefas.append(tarefa)
    return

def ver_tarefas(lista_tarefas):
   if not lista_tarefas:
       print("Nenhuma tarefa cadastrada.")
       return
   
   for indice, tarefa in enumerate(lista_tarefas, start=1):
       status = "Concluida" if tarefa["completada"] else "Pendente"
       nome_tarefa = tarefa["nome"]
       descrição = tarefa["descrição"]
       print(f"{indice}. [{status}] {nome_tarefa} - Descrição: {descrição}")
       return

def atualizar_tarefa(lista_tarefas, indice_tarefa):
    indice = indice_tarefa - 1

    if indice < 0 or indice >= len(lista_tarefas):
        print("Índice inválido.")
        return

    novo_nome = input("Digite o novo nome da tarefa:")
    nova_descricao = input("Digite a nova descrição da tarefa:")

    lista_tarefas[indice]["nome"] = novo_nome
    lista_tarefas[indice]["descrição"] = nova_descricao
    print(f"Tarefa {indice_tarefa} atualizada.")

def completar_tarefa(lista_tarefas,indice_tarefa):
    indice = indice_tarefa - 1 
    if indice < 0 or indice >= len(lista_tarefas):
        print("Índice inválido.")
        return

    lista_tarefas[indice]["completada"] = True
    print(f"Tarefa {indice_tarefa} marcada como concluída.")

    return

def deletar_tarefa_completadas(lista_tarefas):
    for tarefa in lista_tarefas.copy():
        if tarefa["completada"]:
            lista_tarefas.remove(tarefa)

    print("Tarefas completadas foram deletadas. Nova lista de tarefas:")
    ver_tarefas(lista_tarefas)

    return

lista_tarefas = []


while True:
    print("\nMENU GERENCIADOR DE LISTA DE TAREFAS")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefa")
    print("3 - Atualizar tarefa")
    print("4 - Completar tarefa")
    print("5 - Remover tarefa completadas")
    print("6 - Sair")
    
    escolha = input("Digite a sua escolha:")

    if escolha == "1":
        nome_tarefa = input("Nome da tarefa:")
        descricao_tarefa = input("Descrição da tarefa:")
        completada = False
        add_tarefa(lista_tarefas, nome_tarefa, descricao_tarefa,completada)

    elif escolha == "2":
        ver_tarefas(lista_tarefas)

    elif escolha == "3":
        if not lista_tarefas:
            print("Cadastre tarefas em sua lista para atualizá-las")
        else:
            ver_tarefas(lista_tarefas)
            indice_tarefa = int(input("Digite o numero da tarefa que será atualizada:"))
            atualizar_tarefa(lista_tarefas, indice_tarefa)
    elif escolha == "4":
        indice_tarefa = int(input("Digite o numero da tarefa que será completada:"))
        completar_tarefa(lista_tarefas, indice_tarefa)

    elif escolha == "5":
        deletar_tarefa_completadas(lista_tarefas)

    elif escolha == "6":
        break
print("Programa Finalizado")

