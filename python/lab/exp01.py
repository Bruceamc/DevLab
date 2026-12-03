# primeiros passos

# print serve para exibir informações na tela.
print ('Olá, mundo!')

# váriaveis retem informações
nome = 'Airton'
idade = 37
cidade = 'Rio de Janeiro'

print ('Meu nome é', nome)
# Primeira forma de exibir

print ('Eu tenho {} anos de idade.'.format(idade))
# Segunda maneira de exibir

print (f'Eu moro em {cidade}')
# Terceira maneira de exibir


# Tipos de dados e como o interpretador entende.
idade = 22
# Entendo como número inteiro: Int (integer).
# Pode fazer operações matemáticas.
print (idade + 5)

idade = '22'
# Entende como str (string) / texto.

print (idade + '5')

# Tipos	    Nome	Exemplo	    Utilização
# int	    Inteiro	22	    Números inteiros
# float	    Decimal	1.75	    Números com casas decimais
# str	    String	'Olá'	    Textos
# bool	    Booleano	True	    Verdadeiro ou falso

# ponto é usado no lugar da vírgula para separar casa decimais.

# função para descobrir o tipo de dado:
print(type(22))
print(type('22'))
print(type(1.75))
print(type(True))


# exercício
nome = 'Carlos' # str / string
idade = 25 # int / integer
altura = 1.80 # float
estudando = True # bolean
peso = 75.5 # float

# correção
print(type('carlos'))
print(type(25))
print(type(1.80))
print(type(True))
print(type(75.5))


# Operações com tipos de dado

idade = '22'
print(int(idade) + 5)
# 1°) "idade" foi definido como string (texto) com " ' ".
# 2°) Foi convertido em int quando definido no print
