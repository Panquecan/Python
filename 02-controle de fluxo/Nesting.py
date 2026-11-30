# NÃO REPITAM ISSO EM CASA
# Nesting = Aninhamento
print("-- Escola --")
media = 6
frequencia = 70
BomAluno = False
# Muitos if é confuso
if media >= 6:
    if frequencia >= 70:
        if BomAluno:
            print("Aluno perfeito")
        else:
            print("Media passou, frequencia passou, mas é mau aluno")
    else:
        print("media boa, mas frequencia ruim e mau aluno")
else:
    print("Reprovou")



match (media, frequencia, BomAluno):
    case (m,f,True) if m >= 6 and f >= 70:
        print("Aluno perfeito")
    case (m,f,False) if m >= 6 and f >= 70:
        print("Passou mas é mau aluno")
    case (m,f,False) if m >= 6 and f < 70:
        print("Faltou muito na escola")
    case (m,f,True) if m < 6:
        print("Reprovou")

