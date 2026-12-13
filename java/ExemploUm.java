/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package meuprojeto;

import java.util.Scanner;

/**
 *
 * @author fferr
 */
public class ExemploUm {

    /**
     * @param args the command line arguments
     * Dentro de uma rotina em JAVA criar um programa que:
        • Solicite ao usuário que digite 5 números inteiros.
        • Utilize um laço de repetição para realizar a leitura dos números.
        • Após a leitura dos números, exibir:
        ✓ A soma de todos os números digitados.
        ✓ A média dos números digitados.
     */
    public static void main(String[] args) {
        // TODO code application logic here
        
        //Declarar e alocar o recurso Scanner -> teclado
        Scanner teclado = new Scanner(System.in);
               
        int soma=0;
        double media = 0.00;
        int num = 0;
        
        
        //Laço para obter 5 números
        for(int i=0;i<5;i++){
            
            //Solicitar o número ao usuário
           System.out.print("Digite um numero inteiro: ");
           
           //capturar o número
           num = teclado.nextInt();   
            
           //Acumular a soma dos números digitados
           soma=soma+num;
           
        }//fim for
        
        //Calcular a média da soma dos números digitados
        media = soma / 5;
         
        System.out.println("Soma = "+soma);
        System.out.println("Media = "+media);
        
    }    
}
