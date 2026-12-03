# Operadores

# Operador      # Significado       # Exemplo
# ==            Igual a             10 == 10
# !=            Diferente de        10 != 5
# >             Maior que           10 > 5
# <             Menor que           5 < 10
# >=            Maior ou igual a    10 >= 10
# <=	        Menor ou igual a    5 <= 10

# Exemplos:
a = 10
b = 5
print(a > b)    # true
print(a == b)   # false
print(a != b)   # true
print(b >= 5)   # true


# Operadores lógicos:
# Operador:     Significado:
# and           E
# or            OU
# not           NÃO (inverte o resultado)

# Exemplos:
idade = 20
print(idade >= 18 and idade <= 30)
# AND As duas condições precisam ser verdadeiras.

idade = 16
print(idade < 18 or idade > 60)
# OR Basta uma das condições ser verdadeira.

estudando = True
print(not estudando)
# NOT inverte o resultado booleano.


# Exercício:
a = 15
b = 10
c = 20
print(a > b and a < c)      # true
print(a > b or a > c)       # true
print(not a == b)           # true
print(a == 15 and b == 10)  # true


print('AAAAA')
idade = 17
tem_autorizacao = True
print(idade >= 18 and tem_autorizacao)  # false
print(idade >= 18 or tem_autorizacao)   # true
print(not tem_autorizacao)              # false
