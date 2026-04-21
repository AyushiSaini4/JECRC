package JAVA_APNA_COLLEGE;
/*
Solid Rectangle : 
* * * * * 
* * * * * 
* * * * * 
* * * * * 
*/
import java.util.*;
public class Pattern1 {
    public static void main(String arg[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter the number of rows : ");
        int r = sc.nextInt();
        System.out.print("Enter the number of columns : ");
        int c = sc.nextInt();
       


        //Outer loop --> Column
        for(int col = 0; col <= c; col++){
            //Inner Loop --> row
            for(int row = 0; row <= r; row++){
                System.out.print("*" + " ");
            }
            System.out.println(" ");
        }
          sc.close();
        
        }
    }
    

