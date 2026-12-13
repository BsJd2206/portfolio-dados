# exercício-1
'''
a = float (input("Digite o primeiro número: "))
b = float (input("Digite o segundo número: "))
c = float (a+b)
print (f"A soma dos dois números é: {c: .3f}")

'''

# exercício-2

while True:
    a = float (input("Digite a primeira nota: "))
    if (a<=10):
        b = float (input("Digite a segunda nota: "))
        if (b<=10):
            c = float (input("Digite a terceira nota: "))
            if (c<=10):
                    d = float ((a+b+c)/3)
        print (f"A média das 3 notas é de: {d: 1f}")
    else:
        repetir = input("Nota inválida! Deseja realizar outro cálculo? (s/n): ")
        if repetir.lower() != 's':
            print("Programa encerrado.")
            break
        