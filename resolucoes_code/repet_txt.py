# Agora vamos solicitar uma string e um número inteiro como entrada. Depois teremos que retornar a string repetida o número de vezes informado.

def repete_string(string, vezes):
    return (string + ' ') * vezes

entrada_string = input("Digite uma string: ")
entrada_vezes = int(input("Digite um número inteiro: "))
resultado = repete_string(entrada_string, entrada_vezes)

print("String repetida: ", resultado)
# Fim do código