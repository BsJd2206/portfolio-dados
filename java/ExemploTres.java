/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package meuprojeto;

import java.util.Scanner;

/**
    Dentro de uma rotina em loop criar um programa que:
    • Solicite ao usuário que digite um número inteiro.
    • Continuar solicitando números enquanto o usuário responder diferente de
    'N'.
    • Ao finalizar o programa exibir:
    ✓ Quantidade de números digitados.
    ✓ Soma dos números digitados.
    ✓ Média dos números digitados.
 */
public class ExemploTres {
    
    
    public static void main(String[] args) {
 //Declarar e alocar o recurso Scanner -> teclado
        Scanner teclado = new Scanner(System.in);
               
        int soma=0;
        int qtde = 0;
        double media = 0.00;     
        
       //Atribuir a letra 'S' como condição SIM 
       String sn = "S";
       
        int num = 0;
        //Faça enquanto sn = 'S' ou <> 'N'
       while ( !sn.equals("N")){
            
            //Solicitar o número ao usuário
           System.out.print("Digite um numero inteiro: ");
           
           //capturar o número
           num = teclado.nextInt();   
            
           //Acumular a soma dos números digitados
           soma=soma+num;
          
           //Incrementar a qtde de numeros
           qtde++;
           
           //Solicitar o número ao usuário
           System.out.print("Deseja continuar (S/N):");  
           sn =  teclado.next().toUpperCase();
           
        }//fim while
        
        //Calcular a média da soma dos números digitados
        media = soma / 5;
        
        System.out.println("Qtde de Numeros = "+qtde);
        System.out.println("Soma = "+soma);
        System.out.println("Media = "+media);       
        
         
    }
    
    
}
