agenda = {
    'cpf': [],
    'nome': [],
    'idade': [],
    'telefone': []
}

while True:
    print("Registre sua agenda")
    cpf=input("Qual o número de CPF da sua pessoa?\n")
    nome=input("Qual o nome da sua pessoa?\n")
    idade=input("Qual a idade da sua pessoa?\n")
    telefone=input("Qual o telefone da sua pessoa?\n")

    agenda['cpf'].append(cpf)
    agenda['nome'].append(nome)
    agenda['idade'].append(idade)
    agenda['telefone'].append(telefone)

    adicionar = input("Deseja adicionar mais uma pessoa? (S/N)\n")

    if adicionar.upper() == 'N':
        break

print(7 * '-' + ' AGENDA ' + 7 * '-')
for i in range(len(agenda['cpf'])):
    print(f'__{i+1}° PESSOA DA AGENDA__')
    print(f"Nome: {agenda['nome'][i]}")
    print(f"Idade: {agenda['idade'][i]}")
    print(f"Telefone: {agenda['telefone'][i]}\n")