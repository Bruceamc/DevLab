# Estruturas condicionais (IF e ELSE)

idade = 20

if idade >= 18:
    print('Você é maior de idade.')
else:
    print('Você é menor de idade.')
    
# "if:" significa "se". Verifica se a condição é verdadeira.
# "else:" significa "senão". Executa o código caso a condição do if seja falsa.
# ":" indica o início de um bloco de código.


# Exercício

# Pergunte a idade do usuário com input().
# Converta a resposta para int.
# Use if para verificar se a idade é maior ou igual a 18.
# Se for, mostre: "Você pode entrar!".
# Caso contrário, mostre: "Você ainda não pode entrar.".

idade = int(input('Quantos anos você tem? '))
if idade >= 18:
    print('Você pode entrar.')
else:
    print('Você ainda não pode entrar.')


# Agora vamos conhecer uma terceira estrutura: elif (abreviação de else if).
# Ela permite verificar uma condição adicional quando o if anterior é falso.
# Imagine um programa que classifica uma pessoa pela idade:
# - Menor de 12 anos: criança.
# - De 12 até 17 anos: adolescente.
# - 18 anos ou mais: adulto.
# Tente criar esse programa utilizando if, elif e else.

idade = int(input('Quantos anos você tem? '))
if idade < 12:
    print('Criança.')
elif idade < 18:
    print('adolescente.')
else :
    print('adulto.')


# Crie um programa que receba uma nota de 0 a 10 e classifique o resultado:
# - Nota maior ou igual a 7: Aprovado.
# - Nota maior ou igual a 5, mas menor que 7: Recuperação.
# - Nota menor que 5: Reprovado.

nota = float(input('Qual a nota? '))
if nota >= 7 :
    print('aprovado.')
elif nota >= 5:
    print('Recuperação.')
else:
    print('reprovado.')


# Seu programa ainda aceita notas negativas ou superiores a 10.
# Por exemplo, uma nota 15 seria classificada como aprovada.
# Como você poderia impedir isso?

nota = float(input('Digite uma nota entre 0 e 10: '))
if nota < 0 or nota > 10:
    # Usamos OR pois basta uma das condições ser verdadeira para que a nota seja considerada inválida.

print('Nota inválida! Digite um valor entre 0 e 10.')
elif nota >= 7:
    print('Aprovado.')
elif nota >= 5:
    print('Recuperação.')
else:
    print('Reprovado.')

    # esse programa avisa quando a nota é inválida, mas não pede para digitá-la novamente.
