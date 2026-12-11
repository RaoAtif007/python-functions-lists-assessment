# Python Functions and Lists Assessment

## Overview
This project contains two separate Python programs. The first creates a result card for one student. The second analyses marks collected from a whole class.

## Programs

### 1. `result_card_generator.py`
- Takes a student's name, digit-only roll number and marks in five subjects.
- Validates marks from 0 to 100.
- Cleans the name using `strip()` and `title()`.
- Calculates total, percentage and grade.
- The overall result is Fail if any subject mark is below 40, regardless of the percentage.
- Prints a formatted result card using f-strings.

### 2. `class_marks_analyzer.py`
- Takes the number of students, then stores student names and marks in separate lists.
- Uses `append()` to add data and validates each mark from 0 to 100.
- Calculates the average, highest and lowest marks, pass count and fail count.
- Identifies the student(s) with the highest and lowest marks.
- Lists students above the class average and sorts marks from highest to lowest.

## Python Concepts Used
- Functions: `def`, parameters, return values
- Strings: `strip()`, `title()`, `isdigit()`, f-strings
- Conditions: `if`, `elif`, `else`
- Loops: `while`, `for`
- Lists: list creation, `append()`, indexing and iteration
- Built-in functions: `len()`, `sum()`, `max()`, `min()`, `sorted()`
- Input validation and exception handling with `try` / `except`

## Project Structure
```text
python-functions-lists-assessment/
├── result_card_generator.py
├── class_marks_analyzer.py
└── README.md
```

## Requirements
- Python 3.8 or later
- No external libraries are required.

## How to Run

Open a terminal in the project folder.

Run the result card program:
```bash
python result_card_generator.py
```

Run the class analyzer:
```bash
python class_marks_analyzer.py
```

On some systems, use `python3` instead of `python`.

## Sample Input and Output

### Program 1: Result Card Generator

Sample input:
```text
Student name:     ali ahmed
Roll number: 1025
English: 85
Mathematics: 92
Computer: 88
Physics: 76
Chemistry: 90
```

Sample output (main result):
```text
Student Name : Ali Ahmed
Roll Number  : 1025
English           :  85.00 / 100
Mathematics       :  92.00 / 100
Computer          :  88.00 / 100
Physics           :  76.00 / 100
Chemistry         :  90.00 / 100
Total Marks  : 431.00 / 500
Percentage   : 86.20%
Grade        : A
Result       : Pass
```

### Program 2: Class Marks Analyzer

Sample input:
```text
Number of students: 4
Ali: 80
Sara: 90
Ahmed: 40
Ayesha: 70
```

Sample output (main result):
```text
Number of students : 4
Class average      : 70.00
Highest mark       : 90.00
Scored by          : Sara
Lowest mark        : 40.00
Scored by          : Ahmed
Students passed    : 3
Students failed    : 1

Students above class average:
- Ali: 80.00
- Sara: 90.00

Marks sorted from highest to lowest:
90.00, 80.00, 70.00, 40.00
```

## Unit Cases & Test Cases with Test Results

The following cases describe the expected behavior. Run each case in the programs to verify it on your computer.

### Result Card Generator

| Test Case | Input / Condition | Expected Test Result |
|---|---|---|
| RC-01 | Marks: 90, 90, 90, 90, 90 | Percentage 90.00%, Grade A+, Pass |
| RC-02 | Marks: 80, 80, 80, 80, 80 | Percentage 80.00%, Grade A, Pass |
| RC-03 | Marks: 70, 70, 70, 70, 70 | Percentage 70.00%, Grade B, Pass |
| RC-04 | Marks: 60, 60, 60, 60, 60 | Percentage 60.00%, Grade C, Pass |
| RC-05 | Marks: 50, 50, 50, 50, 50 | Percentage 50.00%, Grade D, Pass |
| RC-06 | Marks: 39, 100, 100, 100, 100 | Grade A, but overall result Fail because one subject is below 40 |
| RC-07 | Enter -5, then 75 for a subject | Reject -5 and accept 75 |
| RC-08 | Roll number `12A` | Reject it; accept digits-only roll number |
| RC-09 | Name contains extra spaces and lowercase letters | Display cleaned title-case name |

### Class Marks Analyzer

| Test Case | Input / Condition | Expected Test Result |
|---|---|---|
| CM-01 | Marks: 80, 90, 40, 70 | Average 70.00; highest 90; lowest 40; 3 pass; 1 fail |
| CM-02 | Enter 105, then 75 for a mark | Reject 105 and accept 75 |
| CM-03 | All students have the same mark, 60 | Highest and lowest are both 60; all matching names are shown |
| CM-04 | One student with mark 49 | 0 pass and 1 fail |
| CM-05 | One student with mark 50 | 1 pass and 0 fail |
| CM-06 | No student is above the class average | Display `None` in the above-average section |
| CM-07 | Enter zero or text for student count | Reject invalid count and ask again |

**Test result note:** The expected results above are test cases to execute. After running them, update this section with the actual result (Pass/Fail) observed on your machine. Do not report a test as passed unless you have run it.

## Author Details
- GitHub Username: `YOUR_GITHUB_USERNAME`
- Email: `YOUR_EMAIL_ADDRESS`

Replace the placeholders with your own GitHub username and email before submitting. Do not publish an email address unless you are comfortable making it public.
