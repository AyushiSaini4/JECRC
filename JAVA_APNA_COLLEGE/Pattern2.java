package JAVA_APNA_COLLEGE;
/*
Hollow Rectangle:
* * * * *
*       *
*       *
* * * * *
 */
import java.util.*;
public class Pattern2 {
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter number of rows : ");
        int r = sc.nextInt();
        System.out.print("Enter number of columns: ");
        int c = sc.nextInt();
        //Outer Loop -> row
        for(int i = 1; i <= r; i++){
            //Inner Loop -> column
            for(int j = 1; j <= c; j++){
                //Cell
                if(i==1 || j==1 || i==r || j==c){
                    System.out.print("*");
                }
                else{
                    System.out.print(" ");
                }

            }
            System.out.println();
        }

    }
}
