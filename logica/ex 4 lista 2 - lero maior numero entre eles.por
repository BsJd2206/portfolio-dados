programa
{
	
	funcao inicio()
	{
		real n1, n2, n3, n4, x
		escreva ("Digite o primeiro número")
		leia(n1)
		escreva ("Digite o segundo número")
		leia(n2)
		escreva ("Digite o terceiro número")
		leia(n3)
		escreva ("Digite o quarto número")
		leia(n4)
		se (n1>n2 e n1>n3 e n1>n4)
			escreva ("O 1° número é maior que os outros 3!")
			senao
			se (n1<n2 e n2>n4)
				escreva ("O 2° número é maior que os outros 3!")
				senao
			se (n3>n4)
				escreva ("O 3° número é maior que os outros 3!")
				senao 
				escreva ("O 4° número é maior que os outros 3!")

		}
}

/* $$$ Portugol Studio $$$ 
 * 
 * Esta seção do arquivo guarda informações do Portugol Studio.
 * Você pode apagá-la se estiver utilizando outro editor.
 * 
 * @POSICAO-CURSOR = 344; 
 * @PONTOS-DE-PARADA = ;
 * @SIMBOLOS-INSPECIONADOS = ;
 * @FILTRO-ARVORE-TIPOS-DE-DADO = inteiro, real, logico, cadeia, caracter, vazio;
 * @FILTRO-ARVORE-TIPOS-DE-SIMBOLO = variavel, vetor, matriz, funcao;
 */