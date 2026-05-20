notas = []
for i in range(3):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota) 
média = sum(notas) / len(notas)
print(f"A média das notas é {média: .2f}")
if média >= 7:
    print("aluno aprovado!")
else:
    print("aluno reprovado!")