/*
Print the Patter(Inverted Half Pyramid with numbers):
1 2 3 4 5
1 2 3 4
1 2 3
1 2
1
*/


import java.util.*;
public class Pattern7 {
    public static void main(String arg[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter number of rows:");
        int n = sc.nextInt();

        //Outer loop -> row 
        for(int i=1; i<=n; i++){
            for(int j=1; j<=n-i+1; j++){
                System.out.print(j + " ");
            }
            System.out.println();
        }

    }
}
