
valorTotalCompra = float(input("Digite o valor total da compra: "))
metodoPagamento = int(input("Digite o método de pagamento (1 - Pix, 2 - Crédito, 3 - Débito): "))
descontoPix = 10/100
acrescimoCredito = 5/100

if metodoPagamento == 1:
    valorFinal = valorTotalCompra - (valorTotalCompra * descontoPix)
    print(f"Valor final com desconto de 10%: R${valorFinal:.2f}")
    
elif metodoPagamento == 2:
    valorFinal = valorTotalCompra + (valorTotalCompra * acrescimoCredito)
    print(f"Valor final com acréscimo de 5%: R${valorFinal:.2f}")

elif metodoPagamento == 3:
    print(f"Valor final sem desconto ou acréscimo: R${valorTotalCompra:.2f}")

else:
    print("Método de pagamento inválido. Por favor, escolha 1, 2 ou 3.")    

