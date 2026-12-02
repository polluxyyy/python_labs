from datetime import date
from pathlib import Path

from .models import format_student, make_student, student_age
from .serialize import students_from_json, students_to_json


def main():
    folder = Path("data/lab08")
    students = students_from_json(folder / "students_input.json")
    print("Прочитано студентов:", len(students))
    for student in students:
        print(format_student(student))
    print("Возраст Иванова за день до дня рождения:", student_age(students[0], date(2026, 9, 19)))
    output = folder / "students_output.json"
    students_to_json(students, output)
    print("Сохранено в", output)
    print("После повторного чтения записи совпали:", students_from_json(output) == students)

    try:
        students_from_json(folder / "students_bad.json")
    except ValueError as error:
        print("Проверка даты:", error)
    try:
        make_student("Иванов Иван", "2007-09-20", "БИВТ-26-6-3", 7)
    except ValueError as error:
        print("Проверка GPA:", error)


if __name__ == "__main__":
    main()
