"""
Task1B_Student.py
Standalone implementation of Task 1B (Student grades management).
Run: python Task1B_Student.py
"""

from typing import Dict

class Student:
    """
    Task 1B - Student Grades Management (standalone file)
    - Private attributes: __name, __grades (dict)
    - Methods: add_grade(subject, score), calculate_average(), get_info()
    - Validation: subject non-empty, score numeric 0-100
    """
    def __init__(self, name: str, initial_grades: Dict[str, float] = None):
        if not name:
            raise ValueError("Student name cannot be empty.")
        self.__name = name
        self.__grades = {}
        if initial_grades:
            for subj, score in initial_grades.items():
                self.add_grade(subj, score)

    @property
    def name(self) -> str:
        """Read-only name property (setter omitted to keep simple)."""
        return self.__name

    def add_grade(self, subject: str, score: float):
        """Add or update a subject's grade. Score must be numeric and 0-100."""
        if not subject or not isinstance(subject, str):
            raise ValueError("Subject name must be a non-empty string.")
        if not isinstance(score, (int, float)):
            raise TypeError("Score must be a number (int or float).")
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100.")
        self.__grades[subject.strip()] = float(score)
        print(f"[Student] {self.__name} - set {subject.strip()} = {score}")

    def calculate_average(self) -> float:
        """Return the average score (0.0 if no grades)."""
        if not self.__grades:
            return 0.0
        return sum(self.__grades.values()) / len(self.__grades)

    def get_info(self) -> str:
        """Return printable info about the student and their average."""
        avg = self.calculate_average()
        info = f"Student Name: {self.__name} | Average: {avg:.2f}"
        print(info)
        return info

    def view_grades(self) -> Dict[str, float]:
        """Return a copy of the grades dictionary."""
        return dict(self.__grades)

# --- Demonstration / tests ---
def demo():
    print("=== Task 1B Demo (Student) ===")
    s = Student("Alice", {"Math": 90})
    s.add_grade("Physics", 85)
    s.add_grade("Math", 95)  # update existing
    s.get_info()
    print("Grades (safe view):", s.view_grades())
    print("Average (from calculate_average):", s.calculate_average())
    print("\nAttempting invalid operations...")
    try:
        s.add_grade("Cheating", 150)
    except Exception as e:
        print("  Invalid grade prevented:", type(e).__name__, "-", e)
    try:
        s.add_grade("English", "A")
    except Exception as e:
        print("  Non-numeric grade prevented:", type(e).__name__, "-", e)
    try:
        Student("", {})  # invalid creation
    except Exception as e:
        print("  Invalid creation prevented:", type(e).__name__, "-", e)

if __name__ == '__main__':
    demo()
