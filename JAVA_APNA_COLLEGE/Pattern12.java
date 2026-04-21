/*
Print the Pattern (Number Pyramid):
    1
   2 2
  3 3 3
 4 4 4 4
5 5 5 5 5 


*/

import java.util.*;
public class Pattern12 {
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter number of rows:");
        int n = sc.nextInt();

        //Outer loop -> row
        for(int i=1; i<=n; i++){
            //spaces
            for(int j=1; j<=n-i; j++){
                System.out.print(" ");
            }
            //Numbers
            for(int j=1; j<=i;j++ ){
                System.out.print( i + " ");
            }
            System.out.println();
        }

    }
}
