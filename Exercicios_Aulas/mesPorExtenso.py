#meses = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
def mesPorExtenso(m):
    meses = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    return meses[m]


m = int(input("Digite o mês de 1-12: "))
print(mesPorExtenso(m))