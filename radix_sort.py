# // = divisão interia
# 10 % 10 = 0
# Big O notation: O(d*(n+k)) |O = tamanho da lista|k = constante multiplicadora
def counting_sort_por_digito(lista, posicao_digito):
    n = len(lista)
    saida = [0] * n
    contagem = [0] * 10
    for numero in lista:
        digito = (numero // posicao_digito) % 10
        contagem[digito] += 1
    for i in range(1, 10):
        contagem[i] += contagem[i - 1]
    for i in range(n - 1, -1, -1):
        digito = (lista[i] // posicao_digito) % 10
        contagem[digito] -= 1
        saida[contagem[digito]] = lista[i]
    return saida

def radix_sort(lista):
    if not lista:
        return lista
    valor_maximo = max(lista)
    posicao_digito = 1
    while valor_maximo // posicao_digito > 0:
        lista = counting_sort_por_digito(lista, posicao_digito)
        posicao_digito *= 10
    return lista