nota1, nota2, nota3, nota4 = map(float, input().split())

media = (nota1 * 2 + nota2 * 3 + nota3 *4 + nota4 * 1) / 10

print(f"Media: {media:.1f}")
if media >=7:
    print( "Aluno aprovado.")

elif media<5:
    print("Aluno reprovado.")
    
else:
    print("Aluno em exame.")
    
    nota_exame = float(input())

    media_final = (nota_exame + media) /2
    print(f"Nota do exame: {nota_exame:.1f}")
    if media_final >=5:
        print("Aluno aprovado.")
    else:
        print("Aluno reprovado.")
    
    print(f"Media final: {media_final:.1f}")