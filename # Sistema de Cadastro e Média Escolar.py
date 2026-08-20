# Sistema de Cadastro e Média Escolar (Corrigido)

def calcular_media(notas):  # Correção 1: Adicionado o dois-pontos (:)
    soma = sum(notas)
    quantidade = len(notas)
    media = soma / quantidade
    return media

alunos = ["Ana", "Bruno", "Carlos"]
# Correção 3: Adicionada a terceira nota para o Carlos para manter a consistência
notas_turma = [[8.5, 9.0, 7.5], [6.0, 5.5, 6.5], [9.5, 10.0, 8.0]]

for i in range(len(alunos)):
    nome = alunos[i]
    notas_aluno = notas_turma[i]
    
    media_final = calcular_media(notas_aluno)
    
    print(f"O aluno {nome} obteve média: {media_final:.2f}")

    if media_final >= 7:
        print("Situação: Aprovado\n")
    else:  # Correção 2: Adicionado o dois-pontos (:)
        print("Situação: Reprovado\n")
