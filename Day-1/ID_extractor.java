import java.io.*;
import java.util.*;

public class ID_extractor {

    public static Map<Integer, Integer> txtToHash(String fileName) throws IOException {
        Map<Integer, Integer> idCount = new HashMap<>();
        FileReader fr = new FileReader(fileName);
        BufferedReader br = new BufferedReader(fr);
        String currentLine = br.readLine();

        while(currentLine != null) {
            int id = Integer.parseInt(currentLine);

            idCount.put(id, idCount.getOrDefault(id, 0) + 1);

            currentLine = br.readLine();
        }
        
        br.close();    
        return idCount;
    }

    // Finds the product of the three keys with the highest values
    public static long popularProduct(Map<Integer, Integer> map) {
        long product = 1;

        for(int i = 0; i < 3; i++) {
           int mult =  Collections.max(map.entrySet(), Map.Entry.comparingByValue()).getKey();
           map.remove(mult);

           product *= mult;
        }

        return product;
    }

    // Finds the product of the three keys with the lowest values
    public static long nonPopularProduct(Map<Integer, Integer> map) {
        long product = 1;

        for(int i = 0; i < 3; i++) {
            int mult = Collections.min(map.entrySet(), Map.Entry.comparingByValue()).getKey();
            map.remove(mult);

            product *= mult;
        }

        return product;
    }

    public static void main(String[] args) throws IOException {
        long maxProduct = popularProduct(txtToHash("ids.txt"));
        long minProduct = nonPopularProduct(txtToHash("ids.txt"));
        
        System.out.println("Product of three most popular: " + maxProduct);
        System.out.println("Product of three least popular: " + minProduct);
    }

}