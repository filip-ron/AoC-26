import java.util.stream.Stream;
import java.util.stream.Collectors;
import java.util.Comparator;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Map;
import java.io.*;


public class Streams {
    
    public static long getProduct(String fileName, boolean descending) throws IOException {

        Comparator<Map.Entry<Integer, Long>> comparator = Map.Entry.comparingByValue();

        if (descending) {
            comparator = comparator.reversed();
        }
        
        try(Stream<String> lines = Files.lines(Path.of(fileName))) {
            return lines
                .map(Integer::parseInt)
                .collect(Collectors.groupingBy(id -> id, Collectors.counting()))
                .entrySet().stream()
                .sorted(comparator)
                .limit(3)
                .mapToLong(Map.Entry::getKey)
                .reduce(1L, (a,b) -> a * b);
        }
    }

    public static void main(String[] args) throws IOException {
        System.out.println("Top 3: " + getProduct("ids.txt", true));
        System.out.println("Bottom 3: " + getProduct("ids.txt", false));
    }
}
