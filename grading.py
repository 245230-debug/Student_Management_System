GRADE_THRESHOLDS = [
    (95, "A"),
    (80, "B"),
    (70, "C"),
    (60, "D"),
]


def calculate_grade(mark):
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise TypeError("Mark must be a number")
    if mark < 0 or mark > 100:
        raise ValueError("Mark must be between 0 and 100")
    for threshold, grade in GRADE_THRESHOLDS:
        if mark >= threshold:
            return grade
    return "F"