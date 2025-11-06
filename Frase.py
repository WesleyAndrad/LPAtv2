def inverter_palavras_da_frase(frase):

    #Vai quebrar a frase em uma lista de palavras, usando o espaço como separador
    palavras = frase.split()
    #Cria uma lista para guardar as palavras
    palavras_invertidas = []

    for palavra in palavras:
        #Inverte a palavra
        palavra_invertida = palavra [::-1]
        palavras_invertidas.append(palavra_invertida)

    #Junta as palavras numa frase
    nova_frase = ''.join(palavras_invertidas)
    return nova_frase

frase_original = input ("Digite uma frase: ")
frase_processada = inverter_palavras_da_frase(frase_original)

print(f"Original: {frase_original}")
print(f"Invertida: {frase_processada}")