/*
Print the pattern(Butterfly pattern):

*             *
* *         * *
* * *     * * *
* * * * * * * *
* * * * * * * *
* * *     * * *
* *         * *
*             *

*/


import java.util.*;
public class Pattern10 {
    public static void main(String arg[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter Number of rows:");
        int n = sc.nextInt();

        //Upper half
        for(int i=1; i<=n; i++){
            //1st part stars
            for(int j=1; j<=i; j++){
                System.out.print("* ");
            }
            // spaces
            int spaces = 2*(n-i);
            for(int j=1; j<=spaces; j++){
                System.out.print("  ");
            }
            //2nd part stars
            for(int j=1; j<=i; j++){
                System.out.print("* ");
            }
            System.out.println();
        }
        //Lower half
        for(int i=n; i>=1; i--){
            //1st part stars
            for(int j=1; j<=i; j++){
                System.out.print("* ");
            }
            // spaces
            int spaces = 2*(n-i);
            for(int j=1; j<=spaces; j++){
                System.out.print("  ");
            }
            //2nd part stars
            for(int j=1; j<=i; j++){
                System.out.print("* ");
            }
            System.out.println();

        }
        

    }
    
}
