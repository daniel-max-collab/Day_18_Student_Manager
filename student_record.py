import os

RECORD_FILE = "records.txt"

def add_student(name, age, major, filename=RECORD_FILE):
    """Append a student record to filename in the format: name|age|major"""
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{name}|{age}|{major}\n")

def view_students(filename=RECORD_FILE):
    """Read students from filename and print nicely formatted bios.
    Returns a list of dicts for programmatic use.
    """
    if not os.path.exists(filename):
        print("No student records found.")
        return []

    students = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split("|")
            if len(parts) != 3:
                print(f"Skipping invalid line: {line}")
                continue
            name, age, major = parts
            students.append({"name": name, "age": age, "major": major})

    for i, s in enumerate(students, start=1):
        print(f"Student #{i}:")
        print(f"Student Name: {s['name']}")
        print(f"Age: {s['age']}")
        print(f"Major: {s['major']}\n")

    return students

def main():
    print("=== Existing students in records.txt ===")
    view_students()
    print("Adding one test student: Frank, 24, Physics")
    add_student("Frank", 24, "Physics")
    print("\n=== After adding Frank ===")
    view_students()

if __name__ == "__main__":
    main()
