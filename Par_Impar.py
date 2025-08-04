#Par e Impar

numeros = []  # Lista vazia para armazenar os números

for numero_posicao in range(1, 6):  # Pergunta 3 números (você pode mudar o range)
    numero = int(input(f"Digite o {numero_posicao}º número: "))  # Usa f-string para exibir o número correto
    numeros.append(numero)  # Adiciona o número na lista

for numero in numeros:
  if numero % 2 == 0:
    print(f'\n{numero} é par')

  else:
    print(f'\n{numero} é impar')

print("\nNúmeros digitados:", numeros)