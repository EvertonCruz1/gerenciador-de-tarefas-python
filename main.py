#IMPORTAÇÃO DA BIBLIOTECA:

import json #salva em arquivo
import os
ARQUIVO = 'gerenciador_de_tarefas.json'

#ESQUELETO DO PROGRAMA:

def carregar_tarefas():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, 'r') as arquivo:
            return json.load(arquivo) #carrega oque foi salvo
    return[]    
  
def salvar_tarefas(tarefas):
    with open (ARQUIVO, 'w') as arquivo:
        json.dump(tarefas, arquivo, indent=4)

def adicionar_tarefas(tarefas):
    descricao = input('Digite a tarefa: ')
    tarefa = {
        'descricao': descricao,
        'concluida': False
    }
    tarefas.append(tarefa)
    salvar_tarefas(tarefas)
    print('Tarefa adicionada!')

def listar_tarefas(tarefas):
    if not tarefas:
        print('Nenhuma tarefa adicionada!')
        return
    
    print('\nSuas tarefas:')
    for i, tarefa in enumerate(tarefas, start=1):
        status = '✅' if tarefa['concluida'] else '❌'
        print(f"{i} - {tarefa['descricao']} [{status}]")

def concluir_tarefa(tarefas):
    listar_tarefas(tarefas)
    try:
        indice = int(input('Digite o número da tarefa concluida: ')) - 1
        tarefas [indice]['concluida'] = True
        salvar_tarefas(tarefas)
        print('Tarefa marcada como concluida!')
    except(ValueError, IndexError):
        print('Opção inválida!')

def remover_tarefas(tarefas):
    listar_tarefas(tarefas)
    try:
        indice = int(input('Digite o número da tarefa para remover:')) - 1
        tarefas.pop(indice)
        salvar_tarefas(tarefas)
        print('Tarefa removida!')
    except(ValueError, IndexError):
        print('Opção inválida!')
            
#BOAS VINDAS:

print('bem vindo ao meu gerenciador de tarefas!')
nome = input('digite o seu nome:')
print('prazer,',nome)

#MENU INICIAL

tarefas = carregar_tarefas()
while True:
    print('\nMenu:')
    print('1 - Adicionar tarefas')
    print('2 - Listar tarefas')
    print('3 - Concluir tarefas')
    print('4 - Remover tarefas')
    print('5 - Sair')

    opcao = input('Escolha uma opção: ')

#DEFINIÇÕES DE FUNÇÃO

    if opcao == '1':
        adicionar_tarefas(tarefas)

    elif opcao == '2':
        listar_tarefas(tarefas)

    elif opcao == '3':
        concluir_tarefa(tarefas)

    elif opcao == '4':
        remover_tarefas(tarefas)
    
    elif opcao == '5':
        print('Até mais,',nome)
        break

    else:
        print('Opção inválida!')

#FIM