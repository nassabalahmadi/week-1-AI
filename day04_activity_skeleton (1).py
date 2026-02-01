"""
Day 4 Activity: Parse nested dictionaries (student database).
Tasks:
1) Get Alice's AI301 grade
2) Calculate Bob's GPA (weighted by credits)
3) Find all students in CS101
4) Get average grade across all courses
5) Find student with highest GPA
"""

students = {
    "S001": {
        "name": "Alice Chen",
        "courses": {
            "CS101": {"grade": 92, "credits": 3},
            "MATH201": {"grade": 88, "credits": 4},
            "AI301": {"grade": 95, "credits": 3},
        },
        "advisor": "Dr. Smith",
    },
    "S002": {
        "name": "Bob Lee",
        "courses": {
            "CS101": {"grade": 85, "credits": 3},
            "MATH201": {"grade": 90, "credits": 4},
        },
        "advisor": "Dr. Patel",
    },
}


alice=students["S001"]["courses"]["AI301"]["grade"]
print(f"alices grade :{alice}")

gpa = lambda c: sum(x["grade"] * x["credits"] for x in c.values()) / \
                sum(x["credits"] for x in c.values())

bob_gpa=gpa(students["S002"]["courses"])
print(f" bobs gpa {bob_gpa}")


CS101_s=[s["name"] for s in students.values() if "CS101" in s["courses"]]
print((f"CS101 students :{CS101_s}"))

grade=[c["grade"] for s in students.values( ) for c in s["courses"].values()]
avg_grade=sum(grade)//len(grade)
print((f"avrage grade :{avg_grade}"))

alice_gpa=gpa(students["S001"]["courses"])


top=max(alice_gpa,bob_gpa)
print((f"highest gpa :{top}"))