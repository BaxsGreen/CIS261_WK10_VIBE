#Kylendris Hogan
#CIS261
#VIBE Coding

# Student Grade Calculator
# Data structure: Option A - a list of dictionaries with keys:
# 'name', 'id', 'test1', 'test2', 'test3', 'average', 'grade'
#
# Note: A console program cannot reliably detect the physical Escape key,
# so "ESC" means typing ESC at a prompt and pressing Enter.

FILENAME = "student_grades.txt"


def calculate_average(test1, test2, test3):
    """Return the average of the three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    """Return the letter grade for the given average."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def get_test_score(prompt):
    """Prompt until the user enters a valid score between 0 and 100."""
    while True:
        raw = input(prompt).strip()
        try:
            score = float(raw)
        except ValueError:
            print("Invalid input. Please enter a numeric score.")
            continue
        if 0 <= score <= 100:
            return score
        print("Score must be between 0 and 100.")


def add_student(students):
    """Prompt for student data and append a new record to the list."""
    print("\n--- Add New Student (type ESC at the name prompt to cancel) ---")
    name = input("Enter student name: ").strip()
    if name.upper() == "ESC":
        print("Add student cancelled.")
        return
    if not name:
        print("Name cannot be blank. Student not added.")
        return

    student_id = input("Enter student ID: ").strip()
    test1 = get_test_score("Enter Test 1 score: ")
    test2 = get_test_score("Enter Test 2 score: ")
    test3 = get_test_score("Enter Test 3 score: ")

    average = calculate_average(test1, test2, test3)
    grade = calculate_grade(average)

    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade,
    }
    students.append(student)
    print(f"Student '{name}' added successfully.")
    display_student_summary(student)


def display_student_summary(student):
    """Display a summary of a single student's record."""
    name_parts = student["name"].split()
    first_name = name_parts[0]
    last_name = " ".join(name_parts[1:]) if len(name_parts) > 1 else "(none provided)"
    print("\n--- Student Summary ---")
    print(f"First Name:     {first_name}")
    print(f"Last Name:      {last_name}")
    print(f"Student Number: {student['id']}")
    print(f"Test 1:         {student['test1']:.2f}")
    print(f"Test 2:         {student['test2']:.2f}")
    print(f"Test 3:         {student['test3']:.2f}")
    print(f"Grade Average:  {student['average']:.2f}")
    print(f"Letter Grade:   {student['grade']}")


def print_table(students):
    """Print the given student records in a formatted table."""
    header = (f"{'Name':<20} {'ID':<10} {'Test 1':>7} {'Test 2':>7} "
              f"{'Test 3':>7} {'Average':>8} {'Grade':>6}")
    print(header)
    print("-" * len(header))
    for s in students:
        print(f"{s['name']:<20} {s['id']:<10} {s['test1']:>7.2f} "
              f"{s['test2']:>7.2f} {s['test3']:>7.2f} "
              f"{s['average']:>8.2f} {s['grade']:>6}")


def display_students(students):
    """Display all student records in a formatted table."""
    if not students:
        print("\nNo student records to display.")
        return
    print("\n--- All Students ---")
    print_table(students)


def display_statistics(students):
    """Display the highest, lowest, and class average scores,
    along with the grade distribution."""
    if not students:
        print("\nNo student records available for statistics.")
        return
    averages = [s["average"] for s in students]
    highest = max(averages)
    top_students = [s["name"] for s in students if s["average"] == highest]

    print("\n--- Class Statistics ---")
    print(f"Highest average: {highest:.2f} ({', '.join(top_students)})")
    print(f"Lowest average:  {min(averages):.2f}")
    print(f"Class average:   {sum(averages) / len(averages):.2f}")

    print("\n--- Grade Distribution ---")
    for letter in ["A", "B", "C", "D", "F"]:
        count = sum(1 for s in students if s["grade"] == letter)
        label = "student" if count == 1 else "students"
        print(f"{letter}: {count} {label}")


def search_student(students):
    """Search for a student by name (case-insensitive)."""
    if not students:
        print("\nNo student records to search.")
        return
    target = input("\nEnter the student name to search for: ").strip().lower()
    matches = [s for s in students if s["name"].lower() == target]
    if not matches:
        matches = [s for s in students if target in s["name"].lower()]
    if matches:
        print("\n--- Search Results ---")
        print_table(matches)
    else:
        print(f"No student found with the name '{target}'.")


def save_students(students, filename=FILENAME):
    """Save all student records to a pipe-delimited file."""
    try:
        with open(filename, "w") as f:
            for s in students:
                f.write(f"{s['name']}|{s['id']}|{s['test1']:.2f}|"
                        f"{s['test2']:.2f}|{s['test3']:.2f}|"
                        f"{s['average']:.2f}|{s['grade']}\n")
        print(f"Saved {len(students)} record(s) to '{filename}'.")
    except OSError as e:
        print(f"Error: Could not save to '{filename}'. {e}")


def load_students(filename=FILENAME):
    """Load student records from the pipe-delimited file."""
    students = []
    try:
        with open(filename, "r") as f:
            for line_number, line in enumerate(f, start=1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Skipping malformed line {line_number} in '{filename}'.")
                    continue
                name, student_id, test1, test2, test3, average, grade = parts
                try:
                    students.append({
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade,
                    })
                except ValueError:
                    print(f"Skipping line {line_number} with invalid "
                          f"numbers in '{filename}'.")
    except FileNotFoundError:
        print(f"No existing file '{filename}' found. "
              f"Starting with an empty record set.")
    except OSError as e:
        print(f"Error: Could not read '{filename}'. {e}")
    return students


def main():
    print("=" * 45)
    print("       Student Grade Calculator")
    print("=" * 45)

    students = load_students()
    if students:
        print(f"Loaded {len(students)} student record(s) from '{FILENAME}'.")

    while True:
        print("\n--- Main Menu ---")
        print("1. Add a new student")
        print("2. Display all students")
        print("3. Search for a student by name")
        print("4. Display class statistics")
        print("5. Save records to file")
        print("Type ESC to exit the program")
        choice = input("Enter your choice: ").strip()

        if choice.upper() == "ESC":
            save_students(students)
            print("Thank you for using the Student Grade Calculator. Goodbye!")
            break
        elif choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_statistics(students)
        elif choice == "5":
            save_students(students)
        else:
            print("Invalid choice. Please select 1-5 or type ESC to exit.")


if __name__ == "__main__":
    main()
