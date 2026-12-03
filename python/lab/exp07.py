# Exercício: senha de acesso
# Crie um programa que:
# 1. Solicite uma senha ao usuário.
# 2. Enquanto a senha digitada for diferente de "python123", exiba a mensagem "Senha incorreta. Tente novamente!".
# 3. Quando o usuário digitar a senha correta, exiba "Acesso permitido!".
# Dica: você precisará de:
# - input() para receber a senha.
# - while para repetir a solicitação.
# - != para verificar se a senha é diferente da correta.
# Tente montar o código sozinho. Depois, envie sua solução para avaliarmos juntos!

senha = ('123')
s = input('digite a senha: ')
while s != senha:
    print('Senha incorreta! Tente novamente.')
    s = input('digite a senha: ')

# O usuário digita uma senha.
# O Python verifica se s é diferente de senha.
# Se for diferente, executa print(s).
# Volta ao início do while e verifica a mesma condição novamente.
# Como o valor de s nunca muda, a condição continua verdadeira.

#O que está faltando?
#Você precisa solicitar uma nova senha dentro do while, para que o usuário tenha a oportunidade de corrigir a entrada.
