# Sistema de Cadastro e Média Escolar

def calcular_media(notas)
    soma = sum(notas)
    quantidade = len(notas)
    media = soma / quantidade
    return media

alunos = ["Ana", "Bruno", "Carlos"]
notas_turma = [[8.5, 9.0, 7.5], [6.0, 5.5, 6.5], [9.5, 10.0]]

for i in range(len(alunos)):
    nome = alunos[i]
    notas_aluno = notas_turma[i]
    
    media_final = calcular_media(notas_aluno)
    
    print(f"O aluno {nome} obteve média: {media_final}")

    if media_final >= 7:
        print("Situação: Aprovado")
    else
        print("Situação: Reprovado")