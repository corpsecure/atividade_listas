dados = {

}
backup_dados = {

}

while True:
    dados_entrada = input("Digite os dados que deseja inserir:\n")

    dados[dados_entrada] = dados_entrada
    backup_dados[dados_entrada] = dados_entrada

    if len(dados) == 5:
        print("\nDados armazenados:")
        print(dados)
        dados.clear()

    saida = input("Deseja encerrar? Digite S para Sim e N para Não.\n")
    
    if saida.upper() == "S":
        break

print(f"\nDados restantes no dicionário principal: {dados}")

print(f"\nDados do backup: {backup_dados}")
    