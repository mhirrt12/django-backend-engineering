def register_student(name, age, department="Software Engineering"):
    student = {
        "name": name,
        "age": age,
        "department": department
    }

    return student


student1 = register_student(
    name="Kalkidan",
    age=21
)

print(student1)