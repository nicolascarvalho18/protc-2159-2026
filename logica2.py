def formar_maior_numero(digitos):
    n = len(digitos)
    for i in range(n):
        for j in range(i + 1, n):
            if digitos[j] > digitos[i]:
                temp = digitos[i]
                digitos[i] = digitos[j]
                digitos[j] = temp

    numero = 0
    for d in digitos:
        numero = numero * 10 + d

    return numero


def main():
    testes = [
        [8, 6, 3, 0],
        [2, 9, 4, 5],
        [7, 1, 1, 2],
        [0, 0, 9, 8],
        [3, 3, 7, 6]
    ]

    for entrada in testes:
        resultado = formar_maior_numero(entrada[:])  
        print(f"Entrada: {entrada} → Maior número: {resultado}")

main()
