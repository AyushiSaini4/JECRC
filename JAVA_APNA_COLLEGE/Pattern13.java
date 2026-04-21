/*
Print the Pattern(Palindorme Pattern):
        1
      2 1 2
    3 2 1 2 3
  4 3 2 1 2 3 4
5 4 3 2 1 2 3 4 5

*/

import java.util.*;
public class Pattern13 {
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter number of rows: ");
        int n = sc.nextInt();

        //Outer loop -> row
        for(int i=1; i<=n; i++){
            //part 1 -> spaces
            for(int j=1; j<=n-i; j++){
                System.out.print("  ");
            }
            
            //part 1 -> numbers 
            for(int j=i; j>=1; j--){
                System.out.print(j + " ");
            }
            
            //part 2 -> numbers
            for(int j=2 ; j<=i; j++){
                System.out.print(j + " ");
            }
               System.out.println();

        }
       
        
    }
    
}
