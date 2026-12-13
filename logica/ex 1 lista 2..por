programa
{
	
	funcao inicio()
	{
		real sal, sal_novo, y, per
		caracter x
		faca
		{
		escreva ("Escreva o salário atual: R$")
		leia(sal)
		escreva("Digite o percentual do reajuste: ")
		leia (per)
		y=per/100
		sal_novo=sal+(sal*y)
		escreva ("O salário com aumento ficou em: R$", sal_novo)
		escreva("\n Digite # para novo calculo")
	  	leia(x)
	 }   enquanto(x=='#')
	
	}
}

/* $$$ Portugol Studio $$$ 
 * 
 * Esta seção do arquivo guarda informações do Portugol Studio.
 * Você pode apagá-la se estiver utilizando outro editor.
 * 
 * @POSICAO-CURSOR = 169; 
 * @PONTOS-DE-PARADA = ;
 * @SIMBOLOS-INSPECIONADOS = ;
 * @FILTRO-ARVORE-TIPOS-DE-DADO = inteiro, real, logico, cadeia, caracter, vazio;
 * @FILTRO-ARVORE-TIPOS-DE-SIMBOLO = variavel, vetor, matriz, funcao;
 */