# input

nome = input('Digite seu nome: ')
idade = int(input ('Quantos anos você tem? '))
# int() antes de input. Converte a idade recebida em texto para número inteiro.
altura = float(input('Quanto de altura você tem? '))
cidade = input('Em que cidade você nasceu? ')

# Apresentação
print('\n----- CADASTRO -----') # "\n" quebra de linha

print(f'Olá {nome}!')
print(f'No ano que vem você terá {idade + 1} de idade.') # soma dentro.
print(f'Sua altura atual é {altura:.2f} metros')
#":.2f" formatar a altura para sempre apresentar duas casas decimais
print(f'Sua cidade natal é {cidade}.')

# Verificação dos tipos
print('\n----- TIPOS DE DADOS -----')

print(type(nome))
print(type(idade))
print(type(altura))
print(type(cidade))
