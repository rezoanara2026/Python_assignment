scores = {
    "Amina": {"python": 82, "statistics": 76, "calculus": 88},
    "Maya": {"python": 58, "statistics": 64, "calculus": 61},
    "Disha": {"python": 91, "statistics": 89, "calculus": 94},
    "Nora": {"python": 45, "statistics": 52, "calculus": 56}
}

results = {}

for name in scores:
    total = sum(scores[name].values())
    avg = total / 3

    if avg >= 60:
        status = "Pass"
    else:
        status = "Fail"

    results[name] = {
        "Average": round(avg, 2),
        "Status": status
    }

highest = max(results, key=lambda name: results[name]["Average"])

print("Results:", results)
print("Highest Average:", highest)