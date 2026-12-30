import json
import sys

with open(sys.argv[1], encoding="utf-8") as file:
    findings = json.load(file)["findings"]

for finding in findings:
    print(f"{finding['severity'].upper()}: {finding['file']}: {finding['problem']}")

if any(finding["severity"] == "high" for finding in findings):
    print("Result: BLOCKED")
    sys.exit(1)

print("Result: PASSED")