#define as bases da conversão
ANO_EM_DIAS = 365
MES_EM_DIAS = 30

#le os dados em dias
total_dias = int(input("Digite a idade expressa em dias: "))

#calcula os anos
anos = total_dias // ANO_EM_DIAS
dias_restantes = total_dias % ANO_EM_DIAS

#calcula os meses
meses = dias_restantes // MES_EM_DIAS

# Os dias que sobram são os finais
dias = dias_restantes % MES_EM_DIAS

#Mostra os resultados
print(f"Isso corresponde a: {anos} anos, {meses} meses e {dias} dias")