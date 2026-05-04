def fatorial(entrada):
    if entrada == 0:
        return 1
    else:
        return entrada * fatorial(entrada - 1)



print(fatorial(120))