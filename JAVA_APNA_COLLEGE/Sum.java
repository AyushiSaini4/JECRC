package JAVA_APNA_COLLEGE;
/*
Q1. Take 2 variables 'a' & 'b' and print their sum
 */
import java.util.*;
public class Sum {
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter a = " );
        int a = sc.nextInt();
        System.out.print("Enter b = " );
        int b = sc.nextInt();
        int sum = a + b;
        System.out.println("Sum = " + sum);
        sc.close();



    }

}
