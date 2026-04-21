package JAVA_APNA_COLLEGE;
import java.util.*;
public class Input {
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter name: ");
        String name = sc.nextLine();
        System.out.print("Enter surname: ");
        String surname = sc.nextLine();
        System.out.print("Enter age: ");
        int age = sc.nextInt();
        System.out.print("Enter weight: ");
        double weight = sc.nextDouble();
        
        System.out.println("Name : " + name);
        System.out.println("Surname : " + surname);
        System.out.println("Age : " + age);
        System.out.println("Weight : " + weight);

        sc.close();


    }
}
