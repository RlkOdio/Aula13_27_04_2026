total = 0

while True:
    produto = float(input("Digite o valor do produto (ou 0 para finalizar): "))
    if produto == 0:
        break
    total += produto
print(f"O valor total da compra é: R$ {total:.2f}")

