Frutas = ["Maçã","Laranja","Bergamota","Melancia","Banana","Limão","Mamão"]
# Ele vai passar por toda essa lista e printar todos os elementos dentro dela
for x in Frutas:
  print(x)

# Quando for "Laranja" vai parar
for x in Frutas:
   print(x)
   if x == "Laranja":
      break

Nomes = ["João", "Lucas", "Matheus"]
# Se for "Lucas" ele pula ele
for x in Nomes:
  if x == "Lucas":
    continue
  print(x)

print("-- RANGE --")
# Vai passar nos números começando no 0 e incrementando até chegar no número específcio
for x in range(6):
  print(x)
# Vai começar do 4 e incrementar de 2 em 2
for x in range(4,10,2):
    print(x)