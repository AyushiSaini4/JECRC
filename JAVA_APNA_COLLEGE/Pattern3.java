/*
Print the Pattern (Half Pyramid): 
*
* *
* * *
* * * *

*/


import java.util.*;
public class Pattern3 {
    public static void main(String arg[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter number of rows : ");
        int n = sc.nextInt();

        //Outer loop -> row
        for(int i=1; i<=n; i++){
            //Inner loop -> column
            for(int j=1; j<=i; j++){
                System.out.print("*");
            }
            System.out.println();
        }


    }
    
}
