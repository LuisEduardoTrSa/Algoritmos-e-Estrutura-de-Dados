# Bucket = balde
# Big O notation: O(n + k) |K = número de baldes|
def bucket_sort(lista, quantidade_baldes=10):
    # Verifica se a lista está vazia
    if not lista:
        return lista

    valor_minimo = min(lista)
    valor_maximo = max(lista)
    intervalo = ((valor_maximo - valor_minimo) / quantidade_baldes) or 1

    # List comprehenshion
    # Cria 10 listas vazias e coloca dentro de outra lista vazia
    baldes = [[] for _ in range(quantidade_baldes)]

    for numero in lista:
        indice = int((numero - valor_minimo) / intervalo)
        indice = min(indice, quantidade_baldes - 1)
        baldes[indice].append(numero)

    resultado = []
    for balde in baldes:
        resultado.extend(sorted(balde))

    return resultado
