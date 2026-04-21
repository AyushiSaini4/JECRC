package JAVA_APNA_COLLEGE;
//if-else
import java.util.*;
public class ConditionalStatments {
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.println("To check eligiblity for driving");
        System.out.print("Enter your age:");
        int age = sc.nextInt();

        if(age>18){
            System.out.println("Eligible for driving");
        }
        else{
            System.out.println("Not Eligible for driving");
        }
        System.out.println("-------------------------------------------------");
        System.out.println("To check even or odd");

        System.out.print("Enter number:");
        int n = sc.nextInt();

        if(n==0){
            System.out.println("Number is neither even nor odd");
        }
        else if(n%2==0){
            System.out.println("Number is Even");
        }
        else{
            System.out.println("Number is Odd");
        }
        System.out.println("-------------------------------------------------"); 
        System.out.println("To check greater or lesser");  
        System.out.print("Enter a : ");
        int a = sc.nextInt();
        System.out.print("Enter b : ");
        int b = sc.nextInt();

        if(a==b){
            System.out.println("a and b are equal");
        }
        else if(a>b){
            System.out.println("a is greater");
        }
        else{
            System.out.println("b is greater");
        }
        System.out.println("-------------------------------------------------");
        System.out.println("To print hello, bonjour or namaste"); 
        System.out.print("Enter Button: ");
        int button = sc.nextInt();
       
        if(button == 1){
            System.out.println("Hello");
        }
        else if(button == 2){
            System.out.println("Bonjour");
        }
        else if(button == 3){
            System.out.println("Namaste");
        }
        else{
            System.out.println("Invalid choice");
        }
        System.out.println("-------------------------------------------------");
        System.out.println("To print hello, bonjour or namaste"); 
        System.out.print("Enter Button: ");
        int button1 = sc.nextInt();
        switch(button1){
            case 1: System.out.println("Hello");
            break;
            case 2: System.out.println("Bonjour");
            break;
            case 3: System.out.println("Namaste");
            break;
            default: System.out.println("Invalid choice");
        }



        sc.close();
    }
}
