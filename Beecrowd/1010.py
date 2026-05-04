'''

Neste problema, deve-se ler o código de uma peça 1, o número de peças 1, o valor unitário de cada peça 1, o código de uma peça 2, o número de peças 2 e o valor unitário de cada peça 2. Após, calcule e mostre o valor a ser pago.

Entrada
O arquivo de entrada contém duas linhas de dados. Em cada linha haverá 3 valores, respectivamente dois inteiros e um valor com 2 casas decimais.

Saída
A saída deverá ser uma mensagem conforme o exemplo fornecido abaixo, lembrando de deixar um espaço após os dois pontos e um espaço após o "R$". O valor deverá ser apresentado com 2 casas após o ponto.

'''

codigoPeca1, numeroPeca1, valorUnitarioPeca1 = input().split()
codigoPeca2, numeroPeca2, valorUnitarioPeca2 = input().split()
codigoPeca1 = int(codigoPeca1)
numeroPeca1 = int(numeroPeca1)
valorUnitarioPeca1 = float(valorUnitarioPeca1)
codigoPeca2 = int(codigoPeca2)
numeroPeca2 = int(numeroPeca2)
valorUnitarioPeca2 = float(valorUnitarioPeca2)

print("VALOR A PAGAR: R$ %.2f" % ((numeroPeca1 * valorUnitarioPeca1) + (numeroPeca2 * valorUnitarioPeca2)))
