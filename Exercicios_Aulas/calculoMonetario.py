


tipoDeCalculo = input("Digite o tipo de acao que você precisa realizar:")
possiveisOperacoes = [
    "somar", "diminuir", "multiplicar", "dividir", "complexo" 
]

while( tipoDeCalculo not in possiveisOperacoes ):
    print("Operação não encontrada!")
    desejaOutra = input("Operação não encontrada. Deseja ver as opções disponíveis? S/N")
    
    if desejaOutra == "S":
        print(possiveisOperacoes)
    else:
        break