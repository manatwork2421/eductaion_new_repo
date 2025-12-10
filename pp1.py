import json
import os


class EnrollmentError(Exception):
    pass

class ValidationError(Exception):
    pass


class Student:
    def __init__(self, student_id, name):
        if not student_id or not name:
            raise ValidationError("Student ID and name cannot be empty.")
        self._id = student_id
        self._name = name
        self._courses = []  # List of course IDs

    def enroll(self, course):
        if course._id in self._courses:
            raise EnrollmentError(f"{self._name} is already enrolled in {course._title}.")
        self._courses.append(course._id)
        course.add_student(self)

    def drop(self, course):
        if course._id in self._courses:
            self._courses.remove(course._id)
            course.remove_student(self)
        else:
            raise EnrollmentError(f"{self._name} is not enrolled in {course._title}.")

    def to_dict(self):
        return {"id": self._id, "name": self._name, "courses": self._courses}

    @staticmethod
    def from_dict(data):
        s = Student(data["id"], data["name"])
        s._courses = data.get("courses", [])
        return s

    def __str__(self):
        return f"Student({self._id}, {self._name})"

# ----------------------------
# Course Class
# ----------------------------
class Course:
    def __init__(self, course_id, title):
        if not course_id or not title:
            raise ValidationError("Course ID and title cannot be empty.")
        self._id = course_id
        self._title = title
        self._students = []  # List of student IDs

    def add_student(self, student):
        if student._id not in self._students:
            self._students.append(student._id)
            if self._id not in student._courses:
                student._courses.append(self._id)

    def remove_student(self, student):
        if student._id in self._students:
            self._students.remove(student._id)
            if self._id in student._courses:
                student._courses.remove(self._id)

    def to_dict(self):
        return {"id": self._id, "title": self._title, "students": self._students}

    @staticmethod
    def from_dict(data):
        c = Course(data["id"], data["title"])
        c._students = data.get("students", [])
        return c

    def __str__(self):
        return f"Course({self._id}, {self._title})"


class Database:
    def __init__(self, filename="school_data.json"):
        self.filename = filename
        self.students = {}  # id -> Student
        self.courses = {}   # id -> Course
        self.load()

    def save(self):
        data = {
            "students": [s.to_dict() for s in self.students.values()],
            "courses": [c.to_dict() for c in self.courses.values()]
        }
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)
        print("Data saved.")

    def load(self):
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r") as f:
            data = json.load(f)
        self.students = {s["id"]: Student.from_dict(s) for s in data.get("students", [])}
        self.courses = {c["id"]: Course.from_dict(c) for c in data.get("courses", [])}
        print("Data loaded.")

   
    def add_student(self, student_id, name):
        if student_id in self.students:
            raise ValidationError(f"Student ID {student_id} already exists.")
        self.students[student_id] = Student(student_id, name)
        self.save()

    def add_course(self, course_id, title):
        if course_id in self.courses:
            raise ValidationError(f"Course ID {course_id} already exists.")
        self.courses[course_id] = Course(course_id, title)
        self.save()

    def enroll_student(self, student_id, course_id):
        if student_id not in self.students or course_id not in self.courses:
            raise ValidationError("Student or Course ID not found.")
        student = self.students[student_id]
        course = self.courses[course_id]
        student.enroll(course)
        self.save()

    def drop_student(self, student_id, course_id):
        if student_id not in self.students or course_id not in self.courses:
            raise ValidationError("Student or Course ID not found.")
        student = self.students[student_id]
        course = self.courses[course_id]
        student.drop(course)
        self.save()

    # ----------------------------
    # Reports
    # ----------------------------
    def students_in_course(self, course_id):
        if course_id not in self.courses:
            raise ValidationError("Course ID not found.")
        course = self.courses[course_id]
        return [self.students[sid]._name for sid in course._students]

    def courses_of_student(self, student_id):
        if student_id not in self.students:
            raise ValidationError("Student ID not found.")
        student = self.students[student_id]
        return [self.courses[cid]._title for cid in student._courses]

# ----------------------------
# CLI
# ----------------------------
def cli():
    db = Database()
    while True:
        print("\n--- School Management CLI ---")
        print("1. Add Student")
        print("2. Add Course")
        print("3. Enroll Student")
        print("4. Drop Student")
        print("5. Show Students in Course")
        print("6. Show Courses of Student")
        print("7. Exit")
        choice = input("Enter choice: ")

        try:
            if choice == "1":
                sid = input("Student ID: ")
                name = input("Student Name: ")
                db.add_student(sid, name)
            elif choice == "2":
                cid = input("Course ID: ")
                title = input("Course Title: ")
                db.add_course(cid, title)
            elif choice == "3":
                sid = input("Student ID: ")
                cid = input("Course ID: ")
                db.enroll_student(sid, cid)
            elif choice == "4":
                sid = input("Student ID: ")
                cid = input("Course ID: ")
                db.drop_student(sid, cid)
            elif choice == "5":
                cid = input("Course ID: ")
                students = db.students_in_course(cid)
                print(f"Students in course: {students}")
            elif choice == "6":
                sid = input("Student ID: ")
                courses = db.courses_of_student(sid)
                print(f"Courses of student: {courses}")
            elif choice == "7":
                print("Exiting...")
                break
            else:
                print("Invalid choice.")
        except (ValidationError, EnrollmentError) as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    cli()
