def merge_sort(lista):
    if len(lista) <= 1:
        return lista
    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio])
    direita = merge_sort(lista[meio:])
    return intercalar(esquerda, direita)

# Dividir para conquistar
# Append adiciona um resultado no final da lista
# Extend aciona um elemento no final da lista
merge_sort = [9, 8, 2, 3]

def intercalar(esquerda, direita):
    resultado = []
    i = j = 0

    while i < len(esquerda) and j < len(direita):
        if esquerda[i] <= direita[j]:
            resultado.append(esquerda[i])
            i += 1
            print(resultado)
        else:
            resultado.append(direita[j])
            print(resultado)
            j += 1

    resultado.extend(esquerda[i])
    resultado.extend(direita[j])
    return resultado