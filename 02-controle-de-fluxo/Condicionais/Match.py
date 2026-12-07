DiaDaSemana = 2
match (DiaDaSemana):
    case 1:
        print("Domingo")
    case 2:
        print("Segunda-feira")
    case 3:
        print("Terça-feira")
    case 4:
        print("Quarta-feira")
    case 5:
        print("Quinta-feira")
    case 6:
        print("Sexta-feira")
    case 7:
        print("Sábado")

print("-- Escola --")
media = 6
frequencia = 70
BomAluno = False

match (media, frequencia, BomAluno):
    case (m,f,True) if m >= 6 and f >= 70:
        print("Aluno perfeito")
    case (m,f,False) if m >= 6 and f >= 70:
        print("Passou mas é mau aluno")
    case (m,f,False) if m >= 6 and f < 70:
        print("Faltou muito na escola")
    case (m,f,True) if m < 6:
        print("Reprovou")
