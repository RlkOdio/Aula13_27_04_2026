soma = 0

maior = float('-inf')
menor = float('inf')

soma_pares = 0
soma_impares = 0
contador_pares = 0
contador_impares = 0

for i in range(10):
    numero = float(input(f"Digite o {i+1}º número: "))
    soma += numero
    
    if numero > maior:
        maior = numero
    if numero < menor:
        menor = numero
    if numero % 2 == 0:
        soma_pares += numero
        contador_pares += 1
    else:
        soma_impares += numero
        contador_impares += 1

media = soma / 10
print(f"Soma dos números: {soma}")
print(f"Média dos números: {media}")
print(f"Maior número: {maior}")
print(f"Menor número: {menor}")
print(f"Soma dos números pares: {soma_pares}")
print(f"Soma dos números ímpares: {soma_impares}")
print(f"Número de pares: {contador_pares}")
print(f"Número de ímpares: {contador_impares}")

