students = [
    {"id": 1, "name": "Ali", "age": 20, "marks": [80, 75, 90]},
    {"id": 2, "name": "Sara", "age": 21, "marks": [40, 55, 60]},
    {"id": 3, "name": "Ahmed", "age": 19, "marks": [90, 95, 85]},
]


def calc_avg(marks):
    return sum(marks) / len(marks) if marks else 0.0


def add_students(students, stu_id, name, age, marks):
    stu = {
        "id": stu_id,
        "name": name,
        "age": age,
        "marks": marks,
    }
    students.append(stu)


def find_students(stu_id, students):
    for a in students:
        if a["id"] == stu_id:
            return a
    return "Student not found"


def average(students):
    return {a["name"]: round(calc_avg(a["marks"]), 2) for a in students}


def passed(students):
    return [a for a in students if calc_avg(a["marks"]) >= 50]


def top_student(students):
    if not students:
        return "No students in the system"
    best = max(students, key=lambda s: calc_avg(s["marks"]))
    return {
        "id": best["id"],
        "name": best["name"],
        "average": round(calc_avg(best["marks"]), 2),
    }


while True:
    user = input(
        "Type 1 for adding student. "
        "Type 2 for finding student. "
        "Type 3 for calculating student's average. "
        "Type 4 for getting passed students. "
        "Type 5 for getting Top student. "
        "Type 0 for ending the system: "
    )

    try:
        inp = int(user)
    except ValueError:
        print("You didn't enter a valid number")
        continue

    if inp == 0:
        print("Exiting the system. Goodbye!")
        break
    elif inp == 1:
        try:
            stu_id = int(input("Enter id: "))
            name = input("Enter name: ").strip()
            age = int(input("Enter age: "))

            marks = []
            for _ in range(3):
                m = int(input("Enter marks one by one: "))
                marks.append(m)

            add_students(students, stu_id, name, age, marks)
            print("Student added.")
        except ValueError:
            print("Invalid input for ID, age, or marks. Student not added.")
    elif inp == 2:
        try:
            stu_id = int(input("Enter id: "))
            print(find_students(stu_id, students))
        except ValueError:
            print("Please enter a valid numeric ID.")
    elif inp == 3:
        print(average(students))
    elif inp == 4:
        print(passed(students))
    elif inp == 5:
        print(top_student(students))
    else:
        print("Invalid choice. Please choose between 0 and 5.")