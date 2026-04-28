import json
from app.llm_service import triage_customer_message


with open("tests/test_cases.json", "r", encoding="utf-8") as f:
    test_cases = json.load(f)

correct = 0

for test in test_cases:
    result = triage_customer_message(test["input"])

    if result["intent"] == test["expected"]:
        correct += 1

accuracy = correct / len(test_cases)

print("Accuracy:", accuracy)