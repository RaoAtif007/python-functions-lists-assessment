# Student Result Card Generator
# This program creates a result card for one student using functions and strings.

def format_name(name):
    # Removes extra spaces and capitalizes each part of the student's name.
    return name.strip().title()



def get_valid_marks(subject):
    # Keeps asking until valid numeric marks between 0 and 100 are entered.
    while True:
        marks_text = input(f"Enter marks for {subject} (0-100): ").strip()
        try:
            marks = float(marks_text)
            if 0 <= marks <= 100:
                return marks
            print("Invalid marks. Enter a value from 0 to 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_percentage(total, max_total):
    # Calculates and returns the percentage.
    return (total / max_total) * 100


def get_grade(percentage):
    # Returns the grade according to the given percentage ranges.
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    return "Fail"


def get_valid_roll_number():
    # Accepts a roll number containing digits only.
    while True:
        roll_number = input("Enter roll number (digits only): ").strip()
        if roll_number.isdigit():
            return roll_number
        print("Invalid roll number. Use digits only (0-9).")


def main():
    # Collects student information and displays the completed result card.
    print("===== STUDENT RESULT CARD GENERATOR =====")

    while True:
        raw_name = input("Enter student name: ")
        student_name = format_name(raw_name)
        if student_name:
            break
        print("Name cannot be empty.")

    roll_number = get_valid_roll_number()

    subjects = ["English", "Mathematics", "Computer", "Physics", "Chemistry"]
    subject_marks = {}

    for subject in subjects:
        subject_marks[subject] = get_valid_marks(subject)

    total = sum(subject_marks.values())
    max_total = len(subjects) * 100
    percentage = calculate_percentage(total, max_total)
    grade = get_grade(percentage)

    # A score below 40 in any subject causes an overall Fail.
    passed = all(mark >= 40 for mark in subject_marks.values())
    result = "Pass" if passed else "Fail"

    print("\n" + "=" * 43)
    print("              STUDENT RESULT CARD")
    print("=" * 43)
    print(f"Student Name : {student_name}")
    print(f"Roll Number  : {roll_number}")
    print("-" * 43)
    for subject, marks in subject_marks.items():
        print(f"{subject:<18}: {marks:>6.2f} / 100")
    print("-" * 43)
    print(f"Total Marks  : {total:.2f} / {max_total}")
    print(f"Percentage   : {percentage:.2f}%")
    print(f"Grade        : {grade}")
    print(f"Result       : {result}")
    if not passed:
        failed_subjects = [
            subject for subject, marks in subject_marks.items() if marks < 40
        ]
        print("Reason       : Below 40 in " + ", ".join(failed_subjects))
    print("=" * 43)


if __name__ == "__main__":
    main()
