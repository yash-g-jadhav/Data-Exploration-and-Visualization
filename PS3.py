employees = [
    {"emp_id": 101, "name": "Alice", "dept": "HR", "salary": 55000, "year_joined": 2018, "ratings": {"H1": 65, "H2": 70}},
    {"emp_id": 102, "name": "Bob", "dept": "IT", "salary": 75000, "year_joined": 2016, "ratings": {"H1": 80, "H2": 85}},
    {"emp_id": 103, "name": "Charlie", "dept": "Finance", "salary": 68000, "year_joined": 2019, "ratings": {"H1": 55, "H2": 60}},
    {"emp_id": 104, "name": "David", "dept": "IT", "salary": 92000, "year_joined": 2015, "ratings": {"H1": 90, "H2": 88}},
    {"emp_id": 105, "name": "Eva", "dept": "Finance", "salary": 61000, "year_joined": 2020, "ratings": {"H1": 45, "H2": 50}},
    {"emp_id": 106, "name": "Frank", "dept": "HR", "salary": 57000, "year_joined": 2017, "ratings": {"H1": 72, "H2": 75}},
    {"emp_id": 107, "name": "Grace", "dept": "IT", "salary": 83000, "year_joined": 2018, "ratings": {"H1": 60, "H2": 65}},
    {"emp_id": 108, "name": "Helen", "dept": "Finance", "salary": 70000, "year_joined": 2016, "ratings": {"H1": 68, "H2": 70}},
    {"emp_id": 109, "name": "Ian", "dept": "HR", "salary": 60000, "year_joined": 2019, "ratings": {"H1": 58, "H2": 62}},
    {"emp_id": 110, "name": "Jane", "dept": "IT", "salary": 99000, "year_joined": 2014, "ratings": {"H1": 92, "H2": 95}},
]

total = sum(e["salary"] for e in employees)
print(total / len(employees) if employees else 0)

top10=sorted(employees, key = lambda x:x["salary"], reverse=True)[:10]
print("\nTop 10 Highest Paid Employees:")
for e in top10:
    print(f"{e['name']} ({e['dept']}) — ${e['salary']}")

high_salary = [e for e in employees if e["salary"] >= 60000]
percentage = len(high_salary) * 100 / len(employees)
print(f"Percentage of employees earning ≥ 60000: {percentage:.2f}%")
