import csv 
from statistics import mean

GRADE_MAP = {
    "A+": 4.0,
    "A": 4.0,
    "A-": 3.7,
    "B+": 3.3,
    "B": 3.0,
    "B-": 2.7,
    "C+": 2.3,
    "C": 2.0,
    "C-": 1.7,
    "D+": 1.3,
    "D": 1.0,
    "D-": 0.7,
    "F": 0.0
}

def calculate_average(file_path: str) -> float:
    grades = []
    with open(file_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile, skipinitialspace=True)

        fieldnames = [name.strip().strip('"') for name in reader.fieldnames]
        reader.fieldnames = fieldnames

        for row in reader:
            grade_str = row.get("Grade")
            if grade_str is None or grade_str.strip() == "":
                continue

            grade_str = grade_str.strip().strip('"')

            if grade_str not in GRADE_MAP:
                raise ValueError(f"Неизвестная оценка: {grade_str}")
            grades.append(GRADE_MAP[grade_str])
        
        if not grades:
            raise ValueError("В файле нет оценок для подсчёта")
        return mean(grades)