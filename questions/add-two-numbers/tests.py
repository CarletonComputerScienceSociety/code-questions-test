import json
import solution

results = {"passed": 0, "failed": 0, "failures": []}

def run(name, got, expected):
    if got == expected:
        results["passed"] += 1
    else:
        results["failed"] += 1
        results["failures"].append({
            "test": name,
            "message": f"expected {expected} got {got}",
        })

run("test_positive",       solution.add(1, 2),     3)
run("test_both_negative",  solution.add(-3, -4),  -7)
run("test_zero",           solution.add(0, 0),     0)
run("test_mixed",          solution.add(-1, 5),    4)
run("test_large",          solution.add(100, 200), 300)

print(json.dumps(results))
exit(results["failed"])
