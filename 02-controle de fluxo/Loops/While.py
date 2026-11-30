# Enquanto for verdade vai se repetir o que estiver dentro
i = 0
while i < 6:
    print(i)
    # Não tem i++ :( 
    i+= 1

print("-- break --")

j = 1
while j < 6:
  print(j)
  if j == 3:
    # se i chegar a 3 vai break (parar)
    break
  j += 1

print("-- continue --")

k = 0
while k < 6:
  k += 1
  if k == 3:
    # se i chegar a 3 vai pular o 3 
    continue
  print(k)

print("-- else --")
l = 1
while l <= 6:
  print(l)
  l += 1
else:
  print("Passou de 6")