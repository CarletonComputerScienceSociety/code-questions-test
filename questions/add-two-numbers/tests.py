import json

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

run("test_positive",       add(1, 2),     3)
run("test_both_negative",  add(-3, -4),  -7)
run("test_zero",           add(0, 0),     0)
run("test_mixed",          add(-1, 5),    4)
run("test_large",          add(100, 200), 300)

print(json.dumps(results))
exit(results["failed"])
