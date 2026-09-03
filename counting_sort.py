def counting_sort(lista):
    if not lista:
        return lista
    valor_maximo = max(lista)
    contagem = [0] * (valor_maximo + 1)
    for numero in lista:
        contagem[numero] += 1
    resultado = []
    for valor, quantidade in enumerate(contagem):
        resultado.extend([valor] * quantidade)
    return resultado

print('#' * 100)
print([7] * 10)
# Assim ele ira criar uma lista só com 10 elementos dentro (concatenção)
print([0] * 10)
print([0] * 0)