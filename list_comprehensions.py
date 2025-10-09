preco_alimentos = {
    "uva": 10,
    "banana": 20,
    "batatinha": 30
}

data = {
    nome: preco for nome, preco in preco_alimentos.items() if preco > 20
}

print(data)


precos = [10, 30, 20 ,40]

novo_preco = [preco*2 for preco in precos if preco*2 > 20]

print(novo_preco)


produto_disponivel = "disponibilidade"

podemos_oferta = True if produto_disponivel == "disponibilidade" else False

print(podemos_oferta)

lista_tuplas = [("uva", 10), ("banana", 20), ("batatinha", 30)]

novo_dict = {key: value for key, value in lista_tuplas}
print(novo_dict)