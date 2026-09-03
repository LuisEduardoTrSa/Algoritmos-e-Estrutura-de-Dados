def quick_sort(lista):
    if len(lista) <= 1:
        return lista
    pivo = lista[-1]
    menores = [x for x in lista[:-1] if x < pivo]
    maiores_ou_iguais = [x for x in lista[:-1] if x >= pivo]
    return (quick_sort(menores) + [pivo] + quick_sort(maiores_ou_iguais))
# list comprehenshion
lista = [x**2 for x in range(5) if x % 2 == 0 and x > 0]
# x**2 printa os elementos elevados a 2 e if x % 2 == 0 and x > 0 printa apenas os números pares maiores que 0
print(lista)
# Pior e o melhor caso do quick é o(n log) e o caso médio é O(n log n)
# Quando 