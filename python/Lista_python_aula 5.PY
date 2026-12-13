# exercício-1
'''
a = float (input("Digite o primeiro número: "))
b = float (input("Digite o segundo número: "))
c = float (a+b)
print (f"A soma dos dois números é: {c: .3f}")

'''

# exercício-2
'''
while True:
    nome=(input("Digite o nome do aluno: "))
    while True:
        a = float (input("Digite a primeira nota: "))
        if a>=0 and a<=10:
            break
        else:
            print("Nota inválida! Redigite: ")
    while True:
        b = float (input("Digite a segunda nota: "))
        if b>=0 and b<=10:
            break
        else:
            print("Nota inválida! Redigite: ")
    while True:
        c= float (input("Digite a terceira nota: "))
        if c>=0 and c<=10:
            break
        else:
            print("Nota inválida! Redigite: ")
    d = (a+b+c)/3
    print (f"A média das 3 notas é de: {d: 1f}")
    repetir=(input("Deseja novo cálculo? (s/n): "))
    if repetir.lower() != 's':
        print("Programa encerrado.")
        break
'''
        
#3 exercício-3
while True:
    a=int(input("Digite um número par e inteiro: "))
    if a%2==0:
        print("Número é par!")
    else:
        print("Número ímpar.")
    repetir=(input("Deseja novo cálculo? (s/n): "))
    if repetir.lower() != 's':
        print("Programa encerrado.")
        break
    