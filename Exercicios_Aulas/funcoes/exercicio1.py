'''
Construa uma função imc, com dois argumentos (p e a), correspondentes a um peso em kg e uma altura em metros, respectivamente, de um indivíduo. 
A função deverá calcular e retornar o índice de massa corporal do indivíduo.
'''

def imc(p, a):
    return p/(a**2)
print (imc(80, 2.00))