import json

from .models import student_from_dict, student_to_dict


def students_to_json(students: list[dict], path) -> None:
    data = [student_to_dict(rec) for rec in students]
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def students_from_json(path) -> list[dict]:
    with open(path, encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list):
        raise ValueError("В JSON должен быть массив записей")

    students = []
    for number, item in enumerate(data, start=1):
        try:
            students.append(student_from_dict(item))
        except ValueError as error:
            raise ValueError(f"Запись {number}: {error}") from error
    return students
