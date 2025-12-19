

import json
from typing import Dict
from student import Student

class StudentManagementSystem:
    def __init__(self):
        self.students: Dict[str, Student] = {}

    def add_student(self, name: str, grades: Dict[str, int]) -> bool:
        if name in self.students:
            print("Error: Student already exists.")
            return False

        try:
            self.students[name] = Student(name, grades)
            return True
        except ValueError as e:
            print(f"Error: {e}")
            return False

    def update_grade(self, name: str, subject: str, grade: int) -> bool:
        if name not in self.students:
            print("Error: Student not found.")
            return False

        try:
            self.students[name].add_grade(subject, grade)
            return True
        except ValueError as e:
            print(f"Error: {e}")
            return False

    def delete_student(self, name: str) -> bool:
        if name not in self.students:
            print("Error: Student not found.")
            return False

        del self.students[name]
        return True

    def display_records(self) -> None:
        if not self.students:
            print("No student records available.")
            return

        subject_totals = {}
        subject_counts = {}

        print("\n--- Student Records ---")
        for student in self.students.values():
            print(f"\n{student.name}:")
            for subject, grade in student.grades.items():
                print(f"  {subject}: {grade}")

                subject_totals[subject] = subject_totals.get(subject, 0) + grade
                subject_counts[subject] = subject_counts.get(subject, 0) + 1

            print(f"  Average: {student.get_average_grade():.2f}")

        print("\n--- Subject Averages ---")
        for subject in subject_totals:
            avg = subject_totals[subject] / subject_counts[subject]
            print(f"{subject}: {avg:.2f}")

    def save_to_file(self, filename: str = "students.json") -> bool:
        try:
            with open(filename, "w") as f:
                json.dump(
                    {name: student.to_dict() for name, student in self.students.items()},
                    f,
                    indent=2
                )
            return True
        except Exception as e:
            print(f"Error saving data: {e}")
            return False

    def load_from_file(self, filename: str = "students.json") -> bool:
        try:
            with open(filename, "r") as f:
                data = json.load(f)

            self.students = {
                name: Student.from_dict(student_data)
                for name, student_data in data.items()
            }
            return True
        except FileNotFoundError:
            return False
        except Exception as e:
            print(f"Error loading data: {e}")
            return False