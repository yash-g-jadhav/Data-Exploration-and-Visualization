volunteers = [
    {
        "vid": 101,
        "name": "Arjun Mehta",
        "program": "Tree Plantation",
        "hours": {"Q1": 12, "Q2": 15, "Q3": 20, "Q4": 18},
        "city": "Mumbai",
        "year": 2025
    },
    {
        "vid": 102,
        "name": "Sneha Kapoor",
        "program": "Tree Plantation",
        "hours": {"Q1": 8, "Q2": 14, "Q3": 17, "Q4": 10},
        "city": "Goa",
        "year": 2025
    },
    {
        "vid": 103,
        "name": "Rahul Sharma",
        "program": "Food Distribution",
        "hours": {"Q1": 10, "Q2": 12, "Q3": 9, "Q4": 11},
        "city": "Delhi",
        "year": 2024
    },
    {
        "vid": 104,
        "name": "Neha Joshi",
        "program": "Blood Donation Camp",
        "hours": {"Q1": 5, "Q2": 7, "Q3": 10, "Q4": 8},
        "city": "Pune",
        "year": 2025
    },
    {
        "vid": 105,
        "name": "Vikas Patel",
        "program": "Food Distribution",
        "hours": {"Q1": 20, "Q2": 18, "Q3": 22, "Q4": 19},
        "city": "Ahmedabad",
        "year": 2025
    },
    {
        "vid": 106,
        "name": "Ananya Iyer",
        "program": "Food Distribution",
        "hours": {"Q1": 16, "Q2": 18, "Q3": 14, "Q4": 15},
        "city": "Chennai",
        "year": 2025
    },
    {
        "vid": 107,
        "name": "Rohan Das",
        "program": "Tree Plantation",
        "hours": {"Q1": 9, "Q2": 11, "Q3": 10, "Q4": 12},
        "city": "Kolkata",
        "year": 2024
    },
    {
        "vid": 108,
        "name": "Priya Nair",
        "program": "Blood Donation Camp",
        "hours": {"Q1": 14, "Q2": 13, "Q3": 16, "Q4": 15},
        "city": "Bengaluru",
        "year": 2025
    },
    {
        "vid": 109,
        "name": "Suresh Kumar",
        "program": "Food Distribution",
        "hours": {"Q1": 11, "Q2": 9, "Q3": 13, "Q4": 10},
        "city": "Hyderabad",
        "year": 2024
    },
    {
        "vid": 110,
        "name": "Aditi Deshmukh",
        "program": "Tree Plantation",
        "hours": {"Q1": 17, "Q2": 16, "Q3": 19, "Q4": 20},
        "city": "Nashik",
        "year": 2025
    }
]

print("Average hours for tree plantation.")
tree=[v for v in volunteers if v["program"]=="Tree plantation"]
total = sum(sum(v["hours"].values()) for v in volunteers)
print(total / len(volunteers) if volunteers else 0)

for v in volunteers:
    v["total_hours"]=sum(v["hours"].values())

top10=sorted(volunteers, key=lambda x:x["total_hours"], reverse=True)[:10]

for v in top10:
     print(f"vid: {v["vid"]} - name {v["name"]} - hours {v["total_hours"]} ")

retention = [v for v in volunteers if v["year"]==2025]
print(len(retention))