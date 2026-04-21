/*
Print the Pattern (Inverted Half Pyramid):
* * * *
* * *
* *
*

*/


import java.util.*;
public class Pattern4 {
    public static void main(String arg[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter number of rows:");
        int n = sc.nextInt();
        //Outer loop -> row
        for(int i=n; i>=1; i--){
            //Inner loop -> column
            for(int j=1; j<=i; j++){
                System.out.print("*");
            }
            System.out.println("");
        }

    }
    
}
