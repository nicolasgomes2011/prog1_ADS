a = int(input("Digite um número: "))
b = int(input("Digite outro número: "))

#Transformar em numero em extenso

def transformar_em_extenso(numero):
    if numero < 0:
        return "Número negativo"
    
    if numero == 0:
        return "Zero"
    
    unidades = ["", "Um", "Dois", "Três", "Quatro", "Cinco", "Seis", "Sete", "Oito", "Nove"]

    
for i in range(a):
    print("Estou passando agora no primeiro for, i = %d" % i)
    
    for j in range(b):
        print("Estou passando agora no segundo for, j = %d" % j)
