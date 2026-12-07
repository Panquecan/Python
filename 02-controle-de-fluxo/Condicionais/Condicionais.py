x = 123
y = 321
if (y > x):
    print(y,"é maior que",x)

EstaVivo = True
if EstaVivo:
    print("Você esta vivo")

if x < y: print(f"{x} é menor que {y}")

# -- if + Elif --
print("--- IF + ELIF ---")

EstaRespirando = False
if EstaRespirando:
    print("Você está respirando :)")
elif EstaRespirando == False: 
    print("Por favor respire >:(")

nota = 67

if nota >= 90:
    print("Muito super incrível")
elif nota >= 80:
    print("Muito bem")
elif nota >= 70:
    print("Boa")
elif nota >= 60:
    print("Legal")
elif nota >= 50:
    print("Melhore :(")

# -- if + Else --
print("--- IF + ELSE ---")

numero = 7
number = 6
# numero % 2 -> vai pegar o número e dividir por dois e vê se tem resto a divisão ou não tem
if numero % 2 == 0: 
   print(f"{numero} é par")
else:
   print(f"{numero} é ímpar")

print("six") if number > numero else print("seven")

maior = numero if numero > number else number
print("O maior é", maior)

w = 40
z = 40
# Se W for maior W será printado se forem iguais será printado = já se Z for maior Z será printado
print("W") if w > z else print("=") if w == z else print("Z")

# -- if + Elif + Else --
print("--- IF + Elif + ELSE ---")

temperatura = 22

if temperatura >= 30:
  print("Está muito calor")
elif temperatura >= 25:
  print("Está quente")
elif temperatura >= 20:
  print("Está ameno")
else:
  print("Está frio")