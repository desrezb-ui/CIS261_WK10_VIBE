# Desrez Blakeney
# CIS261
# WK10 VIBE Coding

DATA_FILE = "student_grades.txt"


def get_letter_grade(average: float) -> str:
    "Return a letter grade for an average score."
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


class Student:
    "Store a student's ID, three test scores, average, and letter grade."

    def __init__(self, name: str, student_id: str, test_scores: list[float]):
        self.name = name
        self.student_id = student_id
        self.test_scores = test_scores
        self.average = sum(test_scores) / len(test_scores)
        self.grade = get_letter_grade(self.average)


def get_nonempty_text(prompt: str) -> str:
    "Prompt until the user enters text that can be stored in the file format."
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field cannot be blank.")
        elif "|" in value:
            print("The pipe character (|) cannot be used.")
        else:
            return value


def get_test_score(test_number: int) -> float:
    "Prompt for one test score between 0 and 100."
    while True:
        entry = input(f"Enter test score {test_number} (0-100): ").strip()
        try:
            score = float(entry)
        except ValueError:
            print("Please enter a numeric score.")
            continue

        if 0 <= score <= 100:
            return (score, 2)
        print("Test scores must be between 0 and 100.")


def add_student(students: list[Student]) -> None:
    "Collect and add one student record."
    print("\nAdd New Student")
    name = get_nonempty_text("Student name: ")
    student_id = get_nonempty_text("Student ID: ")
    test_scores = [get_test_score(number) for number in range(1, 4)]
    student = Student(name, student_id, test_scores)
    students.append(student)
    print(
        f"Added {student.name}: average {student.average:.2f}, "
        f"grade {student.grade}."
    )


def display_students(students: list[Student]) -> None:
    "Display all student records in a formatted table."
    if not students:
        print("\nNo student records to display.")
        return

    headers = ["Name", "Student ID", "Test 1", "Test 2", "Test 3", "Average", "Grade"]
    rows = [
        [
            student.name,
            student.student_id,
            *(f"{score:.2f}" for score in student.test_scores),
            f"{student.average:.2f}",
            student.grade,
        ]
        for student in students
    ]
    widths = [
        max(len(headers[index]), *(len(row[index]) for row in rows))
        for index in range(len(headers))
    ]

    print()
    print(" | ".join(f"{header:<{widths[index]}}" for index, header in enumerate(headers)))
    print("-+-".join("-" * width for width in widths))
    for row in rows:
        print(" | ".join(f"{value:<{widths[index]}}" for index, value in enumerate(row)))


def search_student(students: list[Student]) -> None:
    "Find student records by a case-insensitive exact name match."
    search_name = input("\nEnter the student name to search for: ").strip()
    if not search_name:
        print("Search name cannot be blank.")
        return

    matches = [
        student
        for student in students
        if student.name.casefold() == search_name.casefold()
    ]
    if matches:
        display_students(matches)
    else:
        print(f"No student named '{search_name}' was found.")


def view_class_statistics(students: list[Student]) -> None:
    "Display the highest, lowest, and overall class average."
    if not students:
        print("\nNo student records are available for statistics.")
        return

    highest_average = max(student.average for student in students)
    lowest_average = min(student.average for student in students)
    class_average = sum(student.average for student in students) / len(students)
    highest_students = [
        student.name
        for student in students
        if student.average == highest_average
    ]
    lowest_students = [
        student.name
        for student in students
        if student.average == lowest_average
    ]

    print("\nClass Statistics")
    print(f"Highest average: {highest_average:.2f} ({', '.join(highest_students)})")
    print(f"Lowest average:  {lowest_average:.2f} ({', '.join(lowest_students)})")
    print(f"Class average:   {class_average:.2f}")


def load_students() -> list[Student]:
    "Load student records, skipping malformed lines with a clear warning."
    students = []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as data_file:
            for line_number, line in enumerate(data_file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                name, student_id = fields[0].strip(), fields[1].strip()
                try:
                    test_scores = [float(value) for value in fields[2:5]]
                    saved_average = float(fields[5])
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                if (
                    not name
                    or not student_id
                    or any("|" in value for value in (name, student_id))
                    or any(not 0 <= score <= 100 for score in test_scores)
                    or len(test_scores) != 3
                ):
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                student = Student(name, student_id, test_scores)
                if (
                    f"{student.average:.2f}" != f"{saved_average:.2f}"
                    or fields[6].strip() != student.grade
                ):
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                students.append(student)
    except FileNotFoundError:
        print("No saved records found. Starting with an empty student list.")
    except (OSError, UnicodeError) as error:
        print(f"Unable to load student records: {error}")

    return students


def save_students(students: list[Student]) -> bool:
    "Save all student records in pipe-delimited format."
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as data_file:
            for student in students:
                scores = "|".join(f"{score:.2f}" for score in student.test_scores)
                data_file.write(
                    f"{student.name}|{student.student_id}|{scores}|"
                    f"{student.average:.2f}|{student.grade}\n"
                )
    except OSError as error:
        print(f"Unable to save student records: {error}")
        return False

    print(f"Saved {len(students)} student record(s) to {DATA_FILE}.")
    return True


def display_menu() -> None:
    """Print the main menu."""
    print("\nMain Menu")
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Search Student by Name")
    print("4. View Class Statistics")
    print("5. Save and Exit")
    print("Type ESC and press Enter to save and exit.")


def main() -> None:
    "Load records and run the student grade calculator menu."
    print("Student Grade Calculator")
    students = load_students()

    while True:
        display_menu()
        choice = input("Select an option: ").strip().upper()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            view_class_statistics(students)
        elif choice in ("5", "ESC","\x1b"):
            if save_students(students):
                print("Goodbye!")
                break
            print("Please choose an option to retry saving or continue.")
        else:
            print("Invalid option. Choose 1-5 or type ESC to save and exit.")


if __name__ == "__main__":
    main()
