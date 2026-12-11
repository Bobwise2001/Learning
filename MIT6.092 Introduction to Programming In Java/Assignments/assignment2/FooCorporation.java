public class FooCorporation {
    public static void main(String[] arguments){
        double[] bases = {7.5, 8.2, 10.0};
        int[] hours = {35, 47, 73};
        for (int i=0; i<3; i++){
            calculate(bases[i], hours[i]);
        }
    }

    public static void calculate(double base, int hours){
        double pay = 0.0;
        if (hours>60 || base<8.0){
            System.out.println("Error: the number of hours > 60");
        } else{
            if (hours<40){
                pay = base*hours;
            } else{
                pay = 40*base + (hours-40)*base*1.5;
            }
            System.out.println("pay = " + pay);
        }
    }
        
}
