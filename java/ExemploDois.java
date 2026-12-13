/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package meuprojeto;

import java.util.Scanner;

/**
Dentro de uma rotina em loop criar um programa que:
• Solicite ao usuário que digite um número inteiro.
• Verifique se o número digitado é:
✓ Par
✓ Ímpar
• Após exibir o resultado perguntar ao usuário se deseja continuar (S/N).
• Continuar executando o programa "enquanto(while)" a resposta for diferente de 'N'.
 */
public class ExemploDois {
    
    public static void main(String[] args) {
        
        //Declarar e alocar o recurso Scanner -> teclado
        Scanner teclado = new Scanner(System.in);
       
        //Atribuir a letra 'S' como condição SIM 
       String sn = "S"; 
        int num = 0;
        //Faça enquanto sn = 'S' ou <> 'N'
       while ( !sn.equals("N")){
           
            //Solicitar o número ao usuário
           System.out.print("Digite um numero inteiro: ");
           
           //capturar o número
           num = teclado.nextInt(); 
           
           if(num % 2 == 0){
               System.out.println("O numero "+num+" e PAR.");
           }else{
              System.out.println("O numero "+num+" e IMPAR.");   
           }
              
           
         //Solicitar o número ao usuário
           System.out.print("Deseja continuar (S/N):");  
           sn =  teclado.next().toUpperCase();
           
       }
        
       
       
       
    }
    
}
