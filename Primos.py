def eh_primo(numero):
    if numero < 2:
        return False
    for i in range (2, int(numero**0.5)+1):
        if numero % i == 0:
            return False # Nao e primo
    return True

#Imprime os primos de 1 a 100
print("Números primos de 1 a 100")

for num in range (1, 101):
    if eh_primo(num):
        #Se a função retornar TRUE
        print(f"{num} é primo.")
    else:
        #Se a função retornar FALSE
        print(f"{num} NÃO é primo.")