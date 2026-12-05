import java.util.*;

public class MinimumDistance {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLine()) {
            return;
        }

        String s = sc.nextLine().trim();
        if (!sc.hasNext()) {
            return;
        }
        String w1 = sc.next();
        if (!sc.hasNext()) {
            return;
        }
        String w2 = sc.next();

        String[] words = s.split("\\s+");
        int minDist = Integer.MAX_VALUE;

        if (w1.equals(w2)) {
            int prevIdx = -1;
            for (int i = 0; i < words.length; i++) {
                if (words[i].equals(w1)) {
                    if (prevIdx != -1) {
                        minDist = Math.min(minDist, i - prevIdx);
                    }
                    prevIdx = i;
                }
            }
        } else {
            int lastW1 = -1;
            int lastW2 = -1;
            for (int i = 0; i < words.length; i++) {
                if (words[i].equals(w1)) {
                    lastW1 = i;
                    if (lastW2 != -1) {
                        minDist = Math.min(minDist, Math.abs(lastW1 - lastW2));
                    }
                } else if (words[i].equals(w2)) {
                    lastW2 = i;
                    if (lastW1 != -1) {
                        minDist = Math.min(minDist, Math.abs(lastW1 - lastW2));
                    }
                }
            }
        }

        if (minDist != Integer.MAX_VALUE) {
            System.out.println(minDist);
        }
    }
}
