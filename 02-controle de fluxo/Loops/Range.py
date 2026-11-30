# range(começo, final, incremento)
x = range(1, 10)
print(x)

print(list(range(5))) 
print(list(range(1, 6)))
print(list(range(5, 20, 3)))

r = range(0, 10, 2)
print(6 in r) # pergunta se tem o número nesse range
print(7 in r)

k = range(10)
print(len(k)) # Fala o tamanho do range