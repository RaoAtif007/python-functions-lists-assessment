# Class Marks Analyzer
# This program analyses student marks using lists, loops and functions.


def get_positive_integer(prompt):
    # Reads a whole number greater than zero.
    while True:
        value = input(prompt).strip()
        try:
            number = int(value)
            if number > 0:
                return number
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_valid_mark(student_name):
    # Repeats the prompt until a numeric mark from 0 to 100 is entered.
    while True:
        value = input(f"Enter marks for {student_name} (0-100): ").strip()
        try:
            mark = float(value)
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_class_average(marks):
    # Calculates and returns the average mark for the class.
    return sum(marks) / len(marks)


def show_students_at_mark(names, marks, target_mark):
    # Prints every student who achieved the specified mark.
    matching_names = [
        names[index] for index in range(len(marks))
        if marks[index] == target_mark
    ]
    return ", ".join(matching_names)


def main():
    # Collects class data, calculates statistics and prints the analysis.
    print("===== CLASS MARKS ANALYZER =====")
    student_count = get_positive_integer("How many students are in the class? ")

    names = []
    marks = []

    for index in range(student_count):
        print(f"\nStudent {index + 1}")
        while True:
            name = input("Enter student name: ").strip().title()
            if name:
                break
            print("Name cannot be empty.")

        mark = get_valid_mark(name)
        names.append(name)
        marks.append(mark)

    average = get_class_average(marks)
    highest = max(marks)
    lowest = min(marks)

    passed_count = sum(1 for mark in marks if mark >= 50)
    failed_count = len(marks) - passed_count

    print("\n" + "=" * 45)
    print("              CLASS ANALYSIS")
    print("=" * 45)
    print(f"Number of students : {len(names)}")
    print(f"Class average      : {average:.2f}")
    print(f"Highest mark       : {highest:.2f}")
    print(f"Scored by          : {show_students_at_mark(names, marks, highest)}")
    print(f"Lowest mark        : {lowest:.2f}")
    print(f"Scored by          : {show_students_at_mark(names, marks, lowest)}")
    print(f"Students passed    : {passed_count}")
    print(f"Students failed    : {failed_count}")

    print("\nStudents above class average:")
    above_average_found = False
    for index in range(len(names)):
        if marks[index] > average:
            print(f"- {names[index]}: {marks[index]:.2f}")
            above_average_found = True
    if not above_average_found:
        print("None")

    print("\nMarks sorted from highest to lowest:")
    descending_marks = sorted(marks, reverse=True)
    print(", ".join(f"{mark:.2f}" for mark in descending_marks))
    print("=" * 45)


if __name__ == "__main__":
    main()
