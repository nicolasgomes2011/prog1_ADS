a = float(input())
b = float(input())
c = float(input())

delta = (b ** 2) - (4 * a * c)

if delta < 0 or a == 0:
    print("Impossivel calcular")
else:
    x1 = (- (b) + delta)/2
    x2 = (- (b) - delta)/2
    print(f"R1 = {x1:.5f}")
    print(f"R2 = {x2:.5f}")
