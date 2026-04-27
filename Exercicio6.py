votos_joao = 0
votos_maria = 0

for i in range(10):

    voto = int(input(f"Digite o voto {i+1} (1 para João, 2 para Maria, outro para nulo): "))
    
    if voto == 1:
        votos_joao += 1
        
    elif voto == 2:
        votos_maria += 1


print(f"Votos para João: {votos_joao}")
print(f"Votos para Maria: {votos_maria}")

if votos_joao > votos_maria:
    print("João venceu a eleição!")

elif votos_maria > votos_joao:
    print("Maria venceu a eleição!")

else:
    print("A eleição terminou empatada!")

