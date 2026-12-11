import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class MagicSquares {
    public static boolean testMagic(String pathName) throws IOException {
        // Open the file
        BufferedReader reader = new BufferedReader(new FileReader(pathName));

        boolean isMagic = true;
        int lastSum = -1;
        
        // For each line in the file ...
        String line;
        while ((line = reader.readLine()) != null) {
            if(line.isEmpty()) continue;
            // ... sum each row of numbers
            // [\t ]+ : regular expression, meaning any-round repeat of elements in the character set {\t, " "}
            String[] parts = line.split("[\t ]+");
            int sum = 0;
            try {
                for (String part : parts) {
                sum += Integer.parseInt(part);
            }
            } catch (Exception e) {
                System.out.println(e);
            }
            

            if (lastSum == -1) {
                // If this is the first row, remember the sum
                lastSum = sum;
            } else if (lastSum != sum) {
                // if the sums don't match, it isn't magic, so stop reading
                isMagic = false;
                break;
            }
        }
        
        reader.close();
        return isMagic;
    }

    public static void main(String[] args) throws IOException {
        String[] fileNames = { "./Assignments/assignment7/Mercury.txt", "./Assignments/assignment7/Luna.txt" };
        BufferedReader reader = new BufferedReader(new FileReader(fileNames[0]));

        boolean isMagic = true;
        int lastSum = -1;
        
        // For each line in the file ...
        for (String fileName : fileNames) {
            System.out.println(fileName + " is magic? " + testMagic(fileName));
        }
    }
}
