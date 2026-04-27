alunos = ["Aluno 1", "Aluno 2", "Aluno 3", "Aluno 4"]

for nome in alunos:
    print(f"\n--- Lançando notas para: {nome} ---")
    
    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))
    n3 = float(input("Nota 3: "))
    n4 = float(input("Nota 4: "))
    
    mf = (n1 + n2 + n3 + n4) / 4
    
    if mf >= 7:
        situacao = "Aprovado"
    elif 5 <= mf < 7:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"
    
    print(f"Média Final: {mf:.1f} - Situação: {situacao}")