a = int (input("Digite um valor inteiro e positivo: "))
if a<0:
    print ("O valor não pode ser negativo, nem zero")
b = int(input("Digite um valor inteiro e positivo: "))
if b<0:
        print ("O valor não pode ser negativo")
c = int(input("Digite um valor inteiro e positivo: "))
if c<0:
		print("O valor não pode ser negativo, nem zero")
else:
    r=(a+b)/c 
    s=(b+c)/a
    d=(r+s)/2
print("O resultado de ", r, "+", s, ":2=", d)