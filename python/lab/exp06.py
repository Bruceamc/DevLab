# While 


# Significa "enquanto". Permite repetir um bloco de código enquanto uma condição for verdadeira.

contador = 1
# Criamos uma variável chamada contador, começando em 1.

while contador <= 10:
# O while verifica se contador é menor ou igual a 5.
# Enquanto a condição for verdadeira, o código dentro dele é executado.
    print(contador)
    contador += 1
# contador += 1 aumenta o valor em 1 a cada repetição.
# Quando chega a 6, a condição se torna falsa e a repetição termina.


# Aplicando ao nosso programa de notas
# Podemos utilizar while para solicitar uma nota novamente caso o usuário digite um valor inválido.

nota = float(input('Digite uma nota entre 0 e 10: '))

while nota < 0 or nota > 10:
    print('Nota inválida! Tente novamente.')
    nota = float(input('Digite uma nota entre 0 e 10: '))

if nota >= 7:
    print('Aprovado.')

elif nota >= 5:
    print('Recuperação.')

else:
    print('Reprovado.')


numero = 2
while numero <= 10:
    print(numero)
    numero += 2
# O programa continua repetindo enquanto o número for menor ou igual a 10. 
