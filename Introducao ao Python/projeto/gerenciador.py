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
       print(f"{indice}. [{status}] {nome_tarefa} ")

lista_tarefas = []


while True:
    print("MENU GERENCIADOR DE LISTA DE TAREFAS")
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

    elif escolha =="2":
    
        ver_tarefas(lista_tarefas)

    elif escolha == "6":
        break
print("Programa Finalizado")

