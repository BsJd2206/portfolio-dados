programa
{
	
	funcao inicio()
	{
		inteiro v_m, v_d, mt, vu
		escreva ("Escreva o valor da velocidade máxima permitida: ")
		leia (v_m)
		escreva ("Escreva o valor da velocidade em que o motorista estava dirigindo: ")
		leia (v_d)
		vu = v_d - v_m
		se (v_d > v_m)
		{
			escreva ("O valor ultrapassado é: ", vu)
		}
	
		senao 
		escreva ("Você não possui multas!")
se (v_d <10)
{
escreva ("O valor da multa é de R$50,00", mt)
}
}
		
}
/* $$$ Portugol Studio $$$ 
 * 
 * Esta seção do arquivo guarda informações do Portugol Studio.
 * Você pode apagá-la se estiver utilizando outro editor.
 * 
 * @POSICAO-CURSOR = 383; 
 * @PONTOS-DE-PARADA = ;
 * @SIMBOLOS-INSPECIONADOS = ;
 * @FILTRO-ARVORE-TIPOS-DE-DADO = inteiro, real, logico, cadeia, caracter, vazio;
 * @FILTRO-ARVORE-TIPOS-DE-SIMBOLO = variavel, vetor, matriz, funcao;
 */