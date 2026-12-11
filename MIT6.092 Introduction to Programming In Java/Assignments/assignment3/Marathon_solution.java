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

    public static int fastest(int[] values) {
        int minIndex = 0;
        int minValue = Integer.MAX_VALUE;
        for(int i=0; i<values.length; i++) {
            if (values[i] < minValue) {
                minIndex = i;
                minValue = values[i];
            }
        }
        return minIndex;
    }

    public static int second(int[] values) {
        int secondIdx = -1;
        int minIdx = fastest(values);
        for(int i=0; i<values.length; i++) {
            if (i == minIdx) {
                continue;
            }
            if(secondIdx == -1 || values[i] < values[second]) {
                secondIdx = i;
            }
        }
        return secondIdx;
    }
} 