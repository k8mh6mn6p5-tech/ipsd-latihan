import java.util.Scanner;

public class latihan2 {
    public static void main(String[] args) {
        // Membuat objek Scanner untuk input
        Scanner scanner = new Scanner(System.in);
        
        // INPUT n
        System.out.print("Masukkan bilangan: ");
        int n = scanner.nextInt();

        // IF n mod 2 = 0 THEN
        if (n % 2 == 0) {
            // PRINT "Bilangan Genap"
            System.out.println("Bilangan Genap");
        } else {
            // PRINT "Bilangan Ganjil"
            System.out.println("Bilangan Ganjil");
        }
    }
}