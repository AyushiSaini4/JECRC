/*
Print the Pattern(0-1 Triangle):
1
0 1
1 0 1
0 1 0 1
1 0 1 0 1


*/

import java.util.*;
public class Pattern9 {
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter the number of rows:");
        int n = sc.nextInt();

        //Outer loop -> row 
        for(int i=1; i<=n; i++){
            //Inner loop -> column
            for(int j=1; j<=i; j++){
                int sum = i+j;
                if(sum % 2 == 0){
                    System.out.print("1"); //Even
                }
                else{
                    System.out.print("0"); //Odd
                }

            }
            System.out.println();
        }
    }
}
