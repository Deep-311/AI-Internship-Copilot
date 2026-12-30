
import time
import csv
from collections import Counter

from evaluation_dataset import TEST_CASES
from safe_assessment import safe_assess_internship


results = []

eligibility_correct = 0
coverage_correct = 0
fully_correct = 0
successful_requests = 0

latencies = []

confusion_matrix = Counter()


for case in TEST_CASES:

    print(f"\nRunning {case['id']}...")

    start_time = time.perf_counter()

    response = safe_assess_internship(
        case["student_text"],
        case["jd_text"]
    )

    latency = time.perf_counter() - start_time

    latencies.append(latency)

    expected_eligibility = case["expected_eligibility"]
    expected_coverage = case["expected_coverage"]

    actual_eligibility = None
    actual_coverage = None

    eligibility_match = False
    coverage_match = False

    if response["success"]:

        successful_requests += 1

        data = response["data"]

        actual_eligibility = (
            data["academic_eligibility"]["status"]
        )

        actual_coverage = (
            data["skill_result"]["skill_coverage"]
        )

        eligibility_match = (
            actual_eligibility == expected_eligibility
        )

        coverage_match = (
            actual_coverage == expected_coverage
        )

        confusion_matrix[
            (expected_eligibility, actual_eligibility)
        ] += 1

        if eligibility_match:
            eligibility_correct += 1

        if coverage_match:
            coverage_correct += 1

        if eligibility_match and coverage_match:
            fully_correct += 1

    else:

        confusion_matrix[
            (expected_eligibility, "error")
        ] += 1

    results.append({
        "test_id": case["id"],
        "success": response["success"],
        "expected_eligibility": expected_eligibility,
        "actual_eligibility": actual_eligibility,
        "eligibility_correct": eligibility_match,
        "expected_coverage": expected_coverage,
        "actual_coverage": actual_coverage,
        "coverage_correct": coverage_match,
        "fully_correct": eligibility_match and coverage_match,
        "latency_seconds": round(latency, 2),
        "error": response["error"]
    })

    print("Expected eligibility:", expected_eligibility)
    print("Actual eligibility:", actual_eligibility)

    print("Expected coverage:", expected_coverage)
    print("Actual coverage:", actual_coverage)

    print("Latency:", round(latency, 2), "seconds")

    if eligibility_match and coverage_match:
        print("Result: PASSED")
    else:
        print("Result: FAILED")

    # Pause between cases to reduce request bursts.
    time.sleep(5)


# PERFORMANCE METRICS

total = len(TEST_CASES)

eligibility_accuracy = eligibility_correct / total * 100
coverage_accuracy = coverage_correct / total * 100
overall_accuracy = fully_correct / total * 100
completion_rate = successful_requests / total * 100

average_latency = sum(latencies) / total


# ELIGIBLE CLASS PRECISION AND RECALL

true_positives = confusion_matrix[
    ("eligible", "eligible")
]

false_positives = sum(
    count
    for (expected, actual), count in confusion_matrix.items()
    if expected != "eligible" and actual == "eligible"
)

false_negatives = sum(
    count
    for (expected, actual), count in confusion_matrix.items()
    if expected == "eligible" and actual != "eligible"
)

precision = (
    true_positives / (true_positives + false_positives) * 100
    if true_positives + false_positives > 0
    else None
)

recall = (
    true_positives / (true_positives + false_negatives) * 100
    if true_positives + false_negatives > 0
    else None
)


# PRINT SUMMARY

print("\n" + "=" * 50)
print("AI INTERNSHIP COPILOT - EVALUATION REPORT")
print("=" * 50)

print("Total test cases:", total)
print("Successful requests:", successful_requests)

print(f"Completion rate: {completion_rate:.2f}%")
print(f"Eligibility accuracy: {eligibility_accuracy:.2f}%")
print(f"Skill coverage accuracy: {coverage_accuracy:.2f}%")
print(f"Overall exact-match accuracy: {overall_accuracy:.2f}%")

print(
    f"Eligibility precision: {precision:.2f}%"
    if precision is not None
    else "Eligibility precision: N/A"
)

print(
    f"Eligibility recall: {recall:.2f}%"
    if recall is not None
    else "Eligibility recall: N/A"
)

print(f"Average latency: {average_latency:.2f} seconds")


# CONFUSION MATRIX

print("\nCONFUSION MATRIX")

labels = ["eligible", "not_eligible", "unclear"]

for expected in labels:

    print(f"\nExpected: {expected}")

    for actual in labels + ["error"]:

        count = confusion_matrix[(expected, actual)]

        print(f"  Predicted {actual}: {count}")


# EXPORT RESULTS

with open(
    "evaluation_results.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )

    writer.writeheader()
    writer.writerows(results)


print("\nResults saved to evaluation_results.csv")
