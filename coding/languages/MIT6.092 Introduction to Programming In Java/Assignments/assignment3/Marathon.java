class Marathon {
    public static void main (String[] arguments) {
        String[] names = {
            "Elena", "Thomas", "Hamilton", "Suzie", "Phil", "Matt", "Alex",
            "Emma", "John", "James", "Jane", "Emily", "Daniel", "Neda",
            "Aaron", "Kate"
        };

        int[] times = {
            341, 273, 278, 329, 445, 402, 388, 275, 243, 334, 412, 393, 299,
            343, 317, 265
        };

        for (int i = 0; i < names.length; i++) {
            System.out.println(names[i] + ": " + times[i]);
        }

        int best = fastest(times);
        System.out.println("fastest: name = " + names[best]+" time = " + times[best]);

        int second = second(times);
        System.out.println("second: name = " + names[second]+" time = " + times[second]);
    }

    public static int fastest(int[] times) {
        int best = 0;
        for(int i=0; i<times.length; i++) {
            if (times[i] < times[best]) {
                best = i;
            }
        }
        return best;
    }

    public static int second(int[] times) {
        int second = 0;
        int best = fastest(times);
        for(int i=0; i<times.length; i++) {
            if (i == best) {
                continue;
            } else {
                if(times[i] < times[second]) {
                    second = i;
                }
            }
        }
        return second;
    }
} 