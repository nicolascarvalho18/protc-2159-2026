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
        [9, 5, 0, 2],
        [4, 8, 1, 7],
        [6, 3, 2, 4],
        [1, 0, 0, 9],
        [7, 9, 9, 3]
    ]

    for entrada in testes:
        resultado = formar_maior_numero(entrada[:])  
        print(f"Entrada: {entrada} → Maior número: {resultado}")

main()
