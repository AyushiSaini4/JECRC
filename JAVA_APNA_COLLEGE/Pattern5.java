/*
Print the pattern (Inverted Half Pyramid rotated by 180 degree): 
      *
    * *
  * * *
* * * *


*/

import java.util.*;
public class Pattern5 {
        public static void main(String args[]){
            Scanner sc = new Scanner(System.in);
            System.out.print("Enter number of rows:");
            int r = sc.nextInt();

            //Outer loop -> row
            for(int i=1; i<=r; i++){
                //Spaces
                for(int j=1; j<=r-i; j++){
                    System.out.print(" ");
                }
                //Inner loop -> column
                    for(int k=1; k<=i; k++){
                        System.out.print("*");
                    }
                
                System.out.println();
            }
        }


}

