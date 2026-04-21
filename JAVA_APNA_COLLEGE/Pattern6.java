/*
Print the pattern (Half Pyramid with Numbers):
1
1 2 
1 2 3 
1 2 3 4 5


*/


import java.util.*;
public class Pattern6 {
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter number of rows:");
        int n = sc.nextInt();
        //Outer loop -> row
        for(int i=1; i<=n; i++){
            //Inner loop -> column
            for(int j=1; j<=i; j++){
                System.out.print(j + " ");
            }
            System.out.println();
        }
    }
}
