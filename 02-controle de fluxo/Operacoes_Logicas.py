a = 62
b = 45
c = 87

# Tradução "and" = "e"
print("-- AND --")
if a > b and c > a:
    print("As condições são verdadeiras")
else:
    print("As condições não batem")

print("-- OR --")
x = 70
y = 60
z = 80
# Verdade  Falso
if x > y or x > z:
  print("Pelo menos uma das condições é verdadeira")

print("-- NOT --")
c = 3 * (10**8)
s = 3.4 * (10**2)
# Se S NÃO É maior que C vai fazer isso
if not s > c:
  print("S NÃO É maior que C")

print("-- Cadastro --")
senha = 1234
email = "teste@gmail"
Morto = False
if senha == 1234 and email == "teste@gmail" and not Morto == True:
    print("Tudo certo o cadastro")