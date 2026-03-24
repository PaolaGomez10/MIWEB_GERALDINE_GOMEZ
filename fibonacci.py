n = int(input("Ingresa la cantidad de términos: "))

a = 0
b = 1

print("Serie Fibonacci:")

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b