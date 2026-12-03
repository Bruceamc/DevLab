# Experimentos #2

n1 = "10" # string
n2 = 5
soma1 = int(n1) + n2 # n1 convertido para int em "int(n1)"
print(soma1)
# n1 continua sendo string, no entanto.
print(type(n1))
print(type(n2))
print(type(soma1))


# Desafio
# Converta o valor para um número decimal.
# Some 10 ao valor convertido.
# Exiba o resultado.

n3 = "25.50"
soma2 = float(n3) + 10
print (soma2)

# Desafio 2
# Armazene o preço de um produto como texto (str)
# Converta esse preço para float.
# Armazene uma quantidade como número inteiro (int).
# Calcule o valor total da compra.
# Exiba o resultado utilizando uma f-string.
n4 = '1'
n5 = 2
resultado1 = float(n4) + n5
print (resultado1)
resultado2 = int(n4) + n5
print (f'o resultado de {n4} inteiro somado a {n5} é {resultado2}')

print (type(n4))
print (type(n5))
print (type(resultado1))
print (type(resultado2))


# Desafio 3
# Armazene o nome de um produto.
# Armazene o preço como texto (str).
# Armazene a quantidade comprada.
# Converta o preço para float.
# Calcule o valor total.
# Exiba uma mensagem utilizando f-string.

produto = 'Calça'
preco = '2.00'
quantidade = 3
total = float(preco) * quantidade
print(f'Produto: {produto}')
print(f'Preço unitário: R$ {float(preco):.2f}')
# "2f" formata número decimal para duas casas depois do ponto.
print(f'Quantidade: {quantidade}')
print(f'Total da compra: R$ {total:.2f}')
