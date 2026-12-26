public abstract class Kendaraan {
    String nama;
    int kecepatanMaks;

    abstract void bergerak();

    void info() {
        System.out.println("Nama Kendaraan: " + nama);
        System.out.println("Kecepatan Maksimal: " + kecepatanMaks + " km/h");
    }
}


class Mobil extends Kendaraan {
    public Mobil(String nama, int kecepatanMaks) {
        this.nama = nama;
        this.kecepatanMaks = kecepatanMaks;
    }

    @Override
    void bergerak() {
        System.out.println(nama + " bergerak dengan kecepatan maksimal " + kecepatanMaks + " km/h.");
    }   
}


class Motor extends Kendaraan {
    public Motor(String nama, int kecepatanMaks) {
        this.nama = nama;
        this.kecepatanMaks = kecepatanMaks;
    }

    @Override
    void bergerak() {
        System.out.println(nama + " bergerak dengan kecepatan maksimal " + kecepatanMaks + " km/h.");
    }   
}


class Main {
    public static void main(String[] args) {
        Kendaraan mobil = new Mobil("Toyota", 180);
        Kendaraan motor = new Motor("Yamaha", 150);

        mobil.info();
        mobil.bergerak();

        motor.info();
        motor.bergerak();
    }
}
