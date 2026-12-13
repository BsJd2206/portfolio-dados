programa
{
	
	funcao inicio()	
	{
	cadeia nome
	real n1, n2, n3, n4, md
	caracter x ='#'
	escreva ("\t\t Programa calcula média de notas \n\n")
	faca // enquanto (x=='#')
	{
		escreva ("Digite o nome do aluno:")
		leia (nome)
		faca
		{
			escreva ("Digite nota 1 (o a 10): ")
			leia (n1)
		}
	enquanto (n1<0 ou n1>10)
	faca
		{
			escreva ("Digite nota 2 (o a 10): ")
			leia (n2)
		}
	enquanto (n2<0 ou n2>10)
	faca
		{
			escreva ("Digite nota 3 (o a 10): ")
			leia (n3)
		}
	enquanto (n3<0 ou n3>10)
	faca
		{
			escreva ("Digite nota 4 (o a 10): ")
			leia (n4)
		}
	enquanto (n4<0 ou n4>10)
	md= (n1+n2+n3+n4)/4
	escreva ("\n\n", nome, "tem média=",md)
	se (md>=8) // se (md>=8 e md <=10)
	{
		escreva (" e sua classificação é A \n\n")
	}
	senao
	{
		se (md>=7) // se (md>=7 md <7.9)
		{
			escreva ("e sua classificação é B \n\n")
		}
		senao
		{
			se (md>=5) // se (md>=5 md <6.9)
		escreva ("e sua classificação é C \n\n")
		
		senao
		{
			escreva ("e sua classificação é D \n\n")
		}
	}
	}
	escreva ("\n Digite # para novo cálculo: ")
	leia (x)
	}
	enquanto (x== '#') //
	}
	
}	
	

/* $$$ Portugol Studio $$$ 
 * 
 * Esta seção do arquivo guarda informações do Portugol Studio.
 * Você pode apagá-la se estiver utilizando outro editor.
 * 
 * @POSICAO-CURSOR = 598; 
 * @PONTOS-DE-PARADA = ;
 * @SIMBOLOS-INSPECIONADOS = ;
 * @FILTRO-ARVORE-TIPOS-DE-DADO = inteiro, real, logico, cadeia, caracter, vazio;
 * @FILTRO-ARVORE-TIPOS-DE-SIMBOLO = variavel, vetor, matriz, funcao;
 */