import csv
import os

STUDENT_FILE = "students.csv"
ATTENDANCE_FILE = "attendance.csv"


def initialize_files():
    if not os.path.exists(STUDENT_FILE):
        with open(STUDENT_FILE, "w", newline="") as f:
            csv.writer(f).writerow(["StudentID", "Name"])

    if not os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, "w", newline="") as f:
            csv.writer(f).writerow(["StudentID", "Date", "Status"])


def add_student():
    print("\n--- Add New Student ---")
    sid = input("Enter Student ID (e.g., PS/2023/202): ").strip()
    name = input("Enter Student Name: ").strip()

    if not sid or not name:
        print("Student ID and Name cannot be empty.")
        return

    with open(STUDENT_FILE, "r") as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            if row and row[0] == sid:
                print(f"Student ID '{sid}' already exists.")
                return

    with open(STUDENT_FILE, "a", newline="") as f:
        csv.writer(f).writerow([sid, name])

    print(f"Student '{name}' ({sid}) added successfully.")


def view_students():
    print("\n--- All Students ---")
    with open(STUDENT_FILE, "r") as f:
        reader = list(csv.reader(f))

    if len(reader) <= 1:
        print("No student records found.")
        return

    print("-" * 55)
    print(f"{'Student ID':<22}{'Name':<30}")
    print("-" * 55)
    for row in reader[1:]:
        print(f"{row[0]:<22}{row[1]:<30}")
    print("-" * 55)
    print(f"Total Students: {len(reader) - 1}")


def search_student():
    print("\n--- Search Student ---")
    keyword = input("Enter Student ID or Name to search: ").strip().lower()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    found = False
    with open(STUDENT_FILE, "r") as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            if keyword in row[0].lower() or keyword in row[1].lower():
                if not found:
                    print("\nSearch Results:")
                    print("-" * 55)
                print(f"ID: {row[0]:<22} Name: {row[1]}")
                found = True

    if not found:
        print("No matching student found.")


def mark_attendance():
    print("\n--- Mark Attendance ---")
    date = input("Enter date (YYYY-MM-DD): ").strip()

    if not date:
        print("Date cannot be empty.")
        return

    with open(ATTENDANCE_FILE, "r") as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            if row and row[1] == date:
                print(f"Attendance for {date} already exists. Cannot re-mark.")
                return

    with open(STUDENT_FILE, "r") as f:
        students = list(csv.reader(f))[1:]

    if not students:
        print("No students registered. Please add students first.")
        return

    print(f"\nMarking attendance for {date}")
    print("(P = Present, A = Absent)\n")

    records = []
    for sid, name in students:
        while True:
            status = input(f"  {sid} - {name} (P/A): ").strip().upper()
            if status in ("P", "A"):
                break
            print("   Invalid input. Please enter P or A.")
        records.append([sid, date, status])

    with open(ATTENDANCE_FILE, "a", newline="") as f:
        csv.writer(f).writerows(records)

    print(f"\nAttendance marked for {len(records)} students on {date}.")


def view_attendance():
    print("\n--- Attendance Records ---")
    with open(ATTENDANCE_FILE, "r") as f:
        reader = list(csv.reader(f))

    if len(reader) <= 1:
        print("No attendance records found.")
        return

    print("-" * 55)
    print(f"{'Student ID':<22}{'Date':<15}{'Status':<12}")
    print("-" * 55)
    for row in reader[1:]:
        status = "Present" if row[2] == "P" else "Absent"
        print(f"{row[0]:<22}{row[1]:<15}{status:<12}")
    print("-" * 55)
    print(f"Total Records: {len(reader) - 1}")


def calculate_percentage():
    print("\n--- Attendance Percentage Report ---")

    with open(STUDENT_FILE, "r") as f:
        students = list(csv.reader(f))[1:]

    if not students:
        print("No students found.")
        return

    with open(ATTENDANCE_FILE, "r") as f:
        records = list(csv.reader(f))[1:]

    if not records:
        print("No attendance records found.")
        return

    summary = {}
    for sid, date, status in records:
        summary.setdefault(sid, {"present": 0, "total": 0})
        summary[sid]["total"] += 1
        if status == "P":
            summary[sid]["present"] += 1

    print("=" * 70)
    print(f"{'Student ID':<22}{'Name':<20}{'Present':<9}{'Total':<8}{'%':<10}")
    print("=" * 70)

    for sid, name in students:
        if sid in summary:
            p = summary[sid]["present"]
            t = summary[sid]["total"]
            pct = (p / t) * 100 if t else 0
            flag = " LOW" if pct < 75 else ""
            print(f"{sid:<22}{name:<20}{p:<9}{t:<8}{pct:.2f}%{flag}")
        else:
            print(f"{sid:<22}{name:<20}{'-':<9}{'-':<8}{'No data':<10}")

    print("=" * 70)
    print("LOW = Below 75% attendance")

def remove_student():
    print("\n--- Remove Student ---")
    sid = input("Enter Student ID to remove: ").strip()

    if not sid:
        print("Student ID cannot be empty.")
        return

    with open(STUDENT_FILE, "r") as f:
        reader = list(csv.reader(f))

    students = reader[1:]
    updated_students = [row for row in students if row[0] != sid]

    if len(students) == len(updated_students):
        print("Student not found.")
        return

    with open(STUDENT_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["StudentID", "Name"])
        writer.writerows(updated_students)

    print("Student removed successfully.")

def main_menu():
    initialize_files()

    while True:
        print("\n" + "=" * 50)
        print("   STUDENT ATTENDANCE MANAGEMENT SYSTEM")
        print("=" * 50)
        print("   1. Add New Student")
        print("   2. View All Students")
        print("   3. Search Student")
        print("   4. Mark Attendance")
        print("   5. View Attendance Records")
        print("   6. Calculate Attendance Percentage")
        print("   7. Remove Student")
        print("   8. Exit")
        print("=" * 50)

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            mark_attendance()
        elif choice == "5":
            view_attendance()
        elif choice == "6":
            calculate_percentage()
        elif choice == "7":
            remove_student()
        elif choice == "8":
            print("\nThank you for using the system. Goodbye!\n")
    
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main_menu()