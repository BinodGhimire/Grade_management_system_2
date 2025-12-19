

from typing import Dict, Any

class Student:
    def __init__(self, name: str, grades: Dict[str, int]):
        if not isinstance(name, str):
            raise ValueError("Student name must be a string.")

        if not isinstance(grades, dict):
            raise ValueError("Grades must be a dictionary.")

        for subject, grade in grades.items():
            if not isinstance(subject, str) or not isinstance(grade, int):
                raise ValueError("Invalid subject or grade type.")
            if not (0 <= grade <= 100):
                raise ValueError("Grade must be between 0 and 100.")

        self.name = name
        self.grades = grades

    def add_grade(self, subject: str, grade: int) -> None:
        if not isinstance(subject, str):
            raise ValueError("Subject must be a string.")
        if not isinstance(grade, int) or not (0 <= grade <= 100):
            raise ValueError("Grade must be an integer between 0 and 100.")

        self.grades[subject] = grade

    def get_average_grade(self) -> float:
        if not self.grades:
            return 0.0
        return sum(self.grades.values()) / len(self.grades)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "grades": self.grades
        }

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Student":
        return Student(name=data["name"], grades=data["grades"])