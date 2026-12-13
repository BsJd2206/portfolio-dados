dia=int(input("Digite dia da semana 1 a 7: "))
match dia:
    case 1:
        print( "Segunda-feira")
    case 2:
        print( "Terça-feira")
    case 3:
        print("Quarta-feira")
    case 4:
        print( "Quinta-feira")
    case 5:
        print("Sexta-feira")
    case 6:
        print( "Sábado")
    case 7:
        print( "Domingo")
    case _: # O "_" é o caso padrão (como o 'default' em outras linguagens)
        print( "Dia inválido")
#print(converter_dia_da_semana(3))
#print(converter_dia_da_semana(8))