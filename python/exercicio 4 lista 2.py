n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))
n3 = float(input("Digite o terceiro número: "))

if n1>n2 and n1>n3:
    print("O 1° número é maior que os outros 2!")
elif n1<n2 and n2>n3:
    print ("O 2° número é maior que os outros 2!")
else:
     print ("O 3° número é maior que os outros 2!")
