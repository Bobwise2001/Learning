public class FooCorporation_solution {
    public static void salary(double base, int hours){
        if (base<8.0) {
            System.out.println("base pay < $8.0/hr");
        } else if(hours>60){
            System.out.println("hours>60");
        } else {
            int overtimehours = 0;
            if (hours>40) {
                overtimehours = hours-40;
                hours = 40;
            }
            double pay = base * hours;
            pay += overtimehours*base*1.5;
            System.out.println("pay = "+pay);
        }
    }
    public static void main(String[] args) {
        salary(7.5, 35);
        salary(8.2, 47);
        salary(10.0, 73);
    }
}
