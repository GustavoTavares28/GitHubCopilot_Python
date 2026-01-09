# Como entrada, receba um número inteiro e verifique se ele é par ou ímpar. Uma dica é: Utilize condicionais para realizar a verificação e, se possível, faça uso do Github Copilot(ou outra IA) para otimizar a estrutura do código.

def verifica_par_impar(numero):
    if numero % 2 == 0:
        return "par"
    else:
        return "ímpar"
    
entrada_numero = int(input("Digite um número inteiro: "))
resultado = verifica_par_impar(entrada_numero)
print(f"O número {entrada_numero} é {resultado}.")
# Fim do código