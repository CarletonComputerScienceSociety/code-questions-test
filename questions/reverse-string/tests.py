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
            "message": f"expected {repr(expected)} got {repr(got)}",
        })

run("test_empty",      solution.reverse(""),        "")
run("test_single",     solution.reverse("a"),       "a")
run("test_normal",     solution.reverse("hello"),   "olleh")
run("test_palindrome", solution.reverse("racecar"), "racecar")
run("test_unicode",    solution.reverse("café"),    "éfac")

print(json.dumps(results))
exit(results["failed"])
