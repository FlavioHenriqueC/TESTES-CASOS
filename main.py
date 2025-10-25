def maximo(a, b):
  if a > b:
    return print("O numero {} é o maior".format(a))
  else:
    return print("O numero {} é o maior".format(b))

#Execução dos Casos de Teste


print("--- Iniciando Casos de Teste da Função 'maximo' ---")
print("\n") 

print("Caso de Teste 1: maximo(10, 20)")
maximo(10, 20)
print("\n") 

print("Caso de Teste 2: maximo(30, 15)")
maximo(30, 15)
print("\n") 

print("Caso de Teste 3: maximo(50, 50)")
maximo(50, 50)
print("\n")

print("--- Fim dos Casos de Teste ---")