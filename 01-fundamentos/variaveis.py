print("----- TIPOS DE VARIÁVEIS ----")

Integer = 17
Float = 3.14
String = "Hello World"
Boolean = True
Complexo = 2 + 3j
Nada = None

print(Integer)
print(Float)
print(String)
print(Boolean)
print(Complexo)
print("Oi eu tenho", Integer, "anos")


print("----- CASTING ----")
a = "1"
x = int(a) # Vai ser o número 1 normal
print(x+6) # Resultado = 7

b = "6.7"
y = float(b)
print(type(y))

c = 123
z = str(c)
print(type(z))
