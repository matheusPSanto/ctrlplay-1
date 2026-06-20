cotacoes = []
continuar = "sim"


def cotar():
    global continuar
    while continuar == "sim":

        produto = str(input("Informe a medicação em falta: "))
        distribuidora = str(input("Informe a distribuidora para cotação: "))
        preco = float(input("Informe preco de custo para cotação: "))
    
        cotacao =  {
        "produto": produto,
        "distribuidora": distribuidora,
        "preco": preco
}

        continuar = input("Deseja continuar? ")

        cotacoes.append(cotacao)

cotar()
    
def cotar1():
    menorpreco = cotacoes[0]["preco"]
    melhorcotacao = cotacoes[0]



    for cotacao in cotacoes:
        if cotacao["preco"] < menorpreco:
            menorpreco = cotacao["preco"]
            melhorcotacao = cotacao

    return melhorcotacao

melhorcotacao = cotar1()


def cotar3():
    for cotacao in cotacoes: 
        print("-------------------------------")
        print("Produto: ", cotacao["produto"]) 
        print("Distribuidora: ", cotacao["distribuidora"]) 
        print("Preço: ", cotacao["preco"])
        print("-------------------------------")

cotar3()

print("a melhor cotação é: ")
print("Produto: ", melhorcotacao["produto"])
print("Distribuidora: ", melhorcotacao["distribuidora"])
print("Preço: ", melhorcotacao["preco"])
print("---------------------")

