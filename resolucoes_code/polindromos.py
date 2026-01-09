# Vamos testar se uma palavra é um palíndromo?! Uma dica é: Utilize conceitos de manipulação de strings para inverter a palavra e comparar com a original.

def eh_palindromo(palavra):
    palavra_invertida = palavra[::-1]
    return palavra == palavra_invertida

entrada_palavra = input("Digite uma palavra: ")
resultado = eh_palindromo(entrada_palavra)

if resultado:
    print(f"A palavra '{entrada_palavra}' é um palíndromo.")
else:
    print(f"A palavra '{entrada_palavra}' não é um palíndromo.")
    
# Fim do código
