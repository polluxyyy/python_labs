from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def validate_student(rec: dict) -> None:
    if not isinstance(rec, dict):
        raise ValueError("Запись должна быть словарём")
    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError("Нужны ровно четыре поля: fio, birthdate, group, gpa")

    for field in ("fio", "group"):
        if not isinstance(rec[field], str) or not rec[field].strip():
            raise ValueError(f"{field}: нужна непустая строка")

    value = rec["birthdate"]
    if not isinstance(value, str):
        raise ValueError("birthdate: нужна строка YYYY-MM-DD")
    try:
        birthday = date.fromisoformat(value)
    except ValueError:
        raise ValueError("birthdate: нужна существующая дата в формате YYYY-MM-DD") from None
    if birthday.isoformat() != value:
        raise ValueError("birthdate: нужен формат YYYY-MM-DD")
    if birthday > date.today():
        raise ValueError("birthdate: дата рождения в будущем")

    gpa = rec["gpa"]
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa: нужно число")
    if not 0 <= gpa <= 5:
        raise ValueError("gpa: значение должно быть от 0 до 5")


def make_student(fio: str, birthdate: str, group: str, gpa: float) -> dict:
    rec = {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}
    validate_student(rec)
    rec["fio"] = fio.strip()
    rec["group"] = group.strip()
    rec["gpa"] = float(gpa)
    return rec


def student_age(rec: dict, today: date | None = None) -> int:
    validate_student(rec)
    if today is None:
        today = date.today()
    birthday = date.fromisoformat(rec["birthdate"])
    age = today.year - birthday.year
    if (today.month, today.day) < (birthday.month, birthday.day):
        age -= 1
    return age


def format_student(rec: dict) -> str:
    age = student_age(rec)
    words = rec["fio"].split()
    initials = "".join(word[0].upper() + "." for word in words[1:])
    name = (words[0] + " " + initials).strip()
    unit = "лет"
    if not 11 <= age % 100 <= 14:
        if age % 10 == 1:
            unit = "год"
        elif 2 <= age % 10 <= 4:
            unit = "года"
    return f"{name} ({rec['group']}), {age} {unit}, GPA {rec['gpa']:.2f}"


def student_to_dict(rec: dict) -> dict:
    validate_student(rec)
    return rec.copy()


def student_from_dict(d: dict) -> dict:
    validate_student(d)
    return make_student(**d)
