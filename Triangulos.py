import math

#Lê ABC
a = int(input("Digite o valor de a: "))
b = int(input("Digite o valor de b: "))
c = int(input("Digite o valor de c: "))

# Verifica se forma um triangulo
# A soma de dois lados deve ser sempre maior que o terceiro lado
if (a < b + c) and (b < a + c) and (c < a + b):
    #Se formam, calcula a area
    #Calcula o semiperimetro (s)
    s = (a + b + c) / 2

    #Calcula a area
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))

    print(f"Os valores formam um triângulo com área de: {area:.2f}")

else:
    #Se não formam, escreve:
    print("Os valores não formam um triângulo.")
    print(f"Valores lidos: a= {a}, b= {b}, c= {c}")
