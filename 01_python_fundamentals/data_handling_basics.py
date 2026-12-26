"""Python fundamentals: lists, dictionaries, functions, and basic summaries."""

records = [
    {"name": "Anu", "department": "Sales", "score": 82},
    {"name": "Bala", "department": "Analytics", "score": 91},
    {"name": "Charan", "department": "Sales", "score": 76},
    {"name": "Divya", "department": "Analytics", "score": 88},
]

def average(values):
    return sum(values) / len(values) if values else 0

scores = [record["score"] for record in records]
department_totals = {}

for record in records:
    department = record["department"]
    department_totals.setdefault(department, []).append(record["score"])

print("Number of records:", len(records))
print("Average score:", round(average(scores), 2))
print("Department averages:")
for department, values in department_totals.items():
    print(f"  {department}: {average(values):.2f}")
