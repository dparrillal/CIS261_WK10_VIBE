# Davian Parrilla
# CIS261
# WK10 VIBE Coding

import math
from pathlib import Path


DATA_FILE = Path("student_grades.txt")


class Student:
    """Store a student's test scores and calculated grade."""

    def __init__(self, name: str, student_id: str, test_scores: list[float]):
        self.name = name
        self.id = student_id
        self.test_scores = test_scores
        self.average = sum(test_scores) / len(test_scores)
        self.grade = calculate_letter_grade(self.average)


def calculate_letter_grade(average: float) -> str:
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def prompt_for_score(test_number: int) -> float:
    while True:
        try:
            score = float(input(f"Enter Test {test_number} score (0-100): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if math.isfinite(score) and 0 <= score <= 100:
            return score
        print("Scores must be between 0 and 100.")


def add_student(students: list[Student]) -> None:
    print("\nAdd a student (names and IDs cannot contain '|').")
    while True:
        name = input("Student name: ").strip()
        if name and "|" not in name:
            break
        print("Enter a name that is not empty and does not contain '|'.")

    while True:
        student_id = input("Student ID: ").strip()
        if student_id and "|" not in student_id:
            break
        print("Enter an ID that is not empty and does not contain '|'.")

    scores = [prompt_for_score(number) for number in range(1, 4)]
    student = Student(name, student_id, scores)
    students.append(student)
    print(
        f"Added {student.name}: average {student.average:.2f}, "
        f"grade {student.grade}."
    )


def format_student_row(student: Student) -> str:
    test_1, test_2, test_3 = student.test_scores
    return (
        f"{student.name:<20} {student.id:<12} "
        f"{test_1:>7.2f} {test_2:>7.2f} {test_3:>7.2f} "
        f"{student.average:>8.2f} {student.grade:>5}"
    )


def display_students(students: list[Student]) -> None:
    if not students:
        print("\nThere are no student records to display.")
        return

    print("\nStudent records")
    print(
        f"{'Name':<20} {'Student ID':<12} "
        f"{'Test 1':>7} {'Test 2':>7} {'Test 3':>7} "
        f"{'Average':>8} {'Grade':>5}"
    )
    print("-" * 75)
    for student in students:
        print(format_student_row(student))


def display_statistics(students: list[Student]) -> None:
    if not students:
        print("\nClass statistics are unavailable; there are no student records.")
        return

    highest = max(students, key=lambda student: student.average)
    lowest = min(students, key=lambda student: student.average)
    class_average = sum(student.average for student in students) / len(students)

    print("\nClass statistics")
    print(f"Highest average: {highest.average:.2f} ({highest.name})")
    print(f"Lowest average:  {lowest.average:.2f} ({lowest.name})")
    print(f"Class average:   {class_average:.2f}")


def search_student(students: list[Student]) -> None:
    if not students:
        print("\nThere are no student records to search.")
        return

    name = input("\nEnter the student's name to search for: ").strip()
    matches = [student for student in students if student.name.casefold() == name.casefold()]
    if matches:
        print("\nMatching student records")
        print(
            f"{'Name':<20} {'Student ID':<12} "
            f"{'Test 1':>7} {'Test 2':>7} {'Test 3':>7} "
            f"{'Average':>8} {'Grade':>5}"
        )
        print("-" * 75)
        for student in matches:
            print(format_student_row(student))
    else:
        print(f"No student named '{name}' was found.")


def load_students() -> list[Student]:
    students = []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as data_file:
            for line_number, line in enumerate(data_file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping malformed record on line {line_number}.")
                    continue

                name, student_id = fields[0].strip(), fields[1].strip()
                try:
                    scores = [float(value) for value in fields[2:5]]
                    float(fields[5])
                    if not name or not student_id or any(
                        not math.isfinite(score) or not 0 <= score <= 100
                        for score in scores
                    ):
                        raise ValueError
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                students.append(Student(name, student_id, scores))
    except FileNotFoundError:
        print("No saved records found. Starting a new student list.")
    except (OSError, UnicodeError) as error:
        print(f"Could not load student records: {error}")
    else:
        print(f"Loaded {len(students)} student record(s).")
    return students


def save_students(students: list[Student]) -> None:
    try:
        with DATA_FILE.open("w", encoding="utf-8") as data_file:
            for student in students:
                scores = "|".join(f"{score:.2f}" for score in student.test_scores)
                data_file.write(
                    f"{student.name}|{student.id}|{scores}|"
                    f"{student.average:.2f}|{student.grade}\n"
                )
    except (OSError, UnicodeError) as error:
        print(f"Could not save student records: {error}")
    else:
        print(f"Saved {len(students)} student record(s) to {DATA_FILE}.")


def main() -> None:
    students = load_students()
    while True:
        print(
            "\nStudent Grade Calculator\n"
            "A - Add a student\n"
            "D - Display all students\n"
            "S - Show class statistics\n"
            "F - Find a student by name\n"
            "Press ESC (then Enter) to save and exit."
        )
        choice = input("Choose an option: ")
        if choice == "\x1b" or choice.strip().casefold() == "esc":
            save_students(students)
            print("Goodbye!")
            break
        if choice.strip().casefold() == "a":
            add_student(students)
        elif choice.strip().casefold() == "d":
            display_students(students)
        elif choice.strip().casefold() == "s":
            display_statistics(students)
        elif choice.strip().casefold() == "f":
            search_student(students)
        else:
            print("Invalid option. Choose A, D, S, F, or press ESC to exit.")


if __name__ == "__main__":
    main()
