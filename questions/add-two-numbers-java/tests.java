import java.util.ArrayList;
import java.util.List;

class Tests {
    static int passed = 0;
    static int failed = 0;
    static List<String> failures = new ArrayList<>();

    static void run(String name, int got, int expected) {
        if (got == expected) {
            passed++;
        } else {
            failed++;
            failures.add(
                "{\"test\": \"" + name + "\", \"message\": \"expected " + expected + " got " + got + "\"}"
            );
        }
    }

    public static void main(String[] args) {
        run("test_positive",      Solution.add(1, 2),     3);
        run("test_both_negative", Solution.add(-3, -4),  -7);
        run("test_zero",          Solution.add(0, 0),     0);
        run("test_mixed",         Solution.add(-1, 5),    4);
        run("test_large",         Solution.add(100, 200), 300);

        StringBuilder sb = new StringBuilder();
        sb.append("{\"passed\": ").append(passed);
        sb.append(", \"failed\": ").append(failed);
        sb.append(", \"failures\": [");
        for (int i = 0; i < failures.size(); i++) {
            if (i > 0) sb.append(", ");
            sb.append(failures.get(i));
        }
        sb.append("]}");
        System.out.println(sb.toString());
        System.exit(failed);
    }
}
