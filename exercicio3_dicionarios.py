agenda = {
    'cpf': [],
    'nome': [],
    'idade': [],
}

menores = {
    'cpf': [],
    'nome': [],
    'idade': [],
}

while True:
    print("Registre sua agenda")
    cpf = input("Qual o número de CPF da sua pessoa?\n")
    nome = input("Qual o nome da sua pessoa?\n")
    idade = int(input("Qual a idade da sua pessoa?\n"))

    agenda['cpf'].append(cpf)
    agenda['nome'].append(nome)
    agenda['idade'].append(idade)

    adicionar = input("Deseja adicionar mais uma pessoa? (S/N)\n")

    if adicionar.upper() == 'N':
        break

for i in range(len(agenda['idade']) - 1, -1, -1):
    if agenda['idade'][i] < 18:
        menores['cpf'].append(agenda['cpf'].pop(i))
        menores['nome'].append(agenda['nome'].pop(i))
        menores['idade'].append(agenda['idade'].pop(i))

print(7 * '-' + ' AGENDA ' + 7 * '-')
print(" OBS: Menores de idade não serão inclusos na agenda.\n")
for i in range(len(agenda['cpf'])):
    print(f'__{i+1}° PESSOA DA AGENDA__')
    print(f"CPF: {agenda['cpf'][i]}")
    print(f"Nome: {agenda['nome'][i]}")
    print(f"Idade: {agenda['idade'][i]}")