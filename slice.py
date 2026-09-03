print(5//2)
lista = [9, 3, 8, 2, 1]
meio = len(lista) //2
print(meio)
esquerda = lista [ :meio]
print(esquerda)
# Aqui ele printa os números do meio para esquerda
direita = lista [meio : ]
print(direita)
# Aqui ele printa os número do meio para a direita
# Caso seja uma quantidade par de números ele vai printar de forma igualitária para os dois lados
# 0 chama o primeiro da lista e -1 chama o último da lista
print(lista[0:3])
# No slice primeiro número indica onde ele começa e o segundo onde termina
print(lista[ : ])
# Caso coloque vazio ele vai do começo até o final