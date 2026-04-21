/*
Print the Pattern(Solid Rhombus):

    * * * * *
   * * * * *
  * * * * *
 * * * * *
* * * * *
  
*/


import java.util.*;
public class Pattern11 {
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
            //stars
            for(int j=1; j<=n; j++){
                System.out.print("*");
            }
            System.out.println();
        }
    }
}
