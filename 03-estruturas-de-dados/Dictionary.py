Carro = {
    "marca": "Honda",
    "modelo": "Civic",
    "ano": 2015,
    "cor": "Cinza",
    "elétrico": False,
    "rodas": ["roda1","roda2","roda3","roda4"]
}
print(Carro)
print(len(Carro))

Idade = 2026 - (Carro.get("ano"))
print(f"A idade do carro é {Idade}")

x = Carro.keys()

print(x)