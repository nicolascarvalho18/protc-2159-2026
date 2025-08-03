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
        [5, 3, 2, 1],
        [4, 3, 1, 1],
        [9, 0, 8, 7],
        [1, 2, 3],
        [7, 5, 7, 1]
    ]

    for entrada in testes:
        resultado = formar_maior_numero(entrada[:])  
        print(f"Entrada: {entrada} → Maior número: {resultado}")

main()
