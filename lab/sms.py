import csv

# ---------------------------------------------------------
# STUDENT CLASS
# ---------------------------------------------------------
class Student:
    def __init__(self, student_id, name, email):
        self.student_id = student_id
        self.name = name
        self.email = email

    def __str__(self):
        return f"{self.student_id} - {self.name} ({self.email})"


# ---------------------------------------------------------
# COURSE CLASS
# ---------------------------------------------------------
class Course:
    def __init__(self, course_code, title, credits):
        self.course_code = course_code
        self.title = title
        self.credits = credits

    def __str__(self):
        return f"{self.course_code} - {self.title} ({self.credits} credits)"


# ---------------------------------------------------------
# ENROLLMENT SYSTEM
# ---------------------------------------------------------
class Enrollment:
    def __init__(self):
        self.records = []         # (Student, Course, grade)
        self.students = {}        # student_id : Student
        self.courses = {}         # course_code : Course

    # --------------------------------
    # STUDENT MANAGEMENT
    # --------------------------------
    def add_student(self, student_id, name, email):
        if student_id in self.students:
            print("Student already exists.")
            return
        self.students[student_id] = Student(student_id, name, email)

    def remove_student(self, student_id):
        if student_id in self.students:
            del self.students[student_id]
            self.records = [r for r in self.records if r[0].student_id != student_id]

    # --------------------------------
    # COURSE MANAGEMENT
    # --------------------------------
    def add_course(self, course_code, title, credits):
        if course_code in self.courses:
            print("Course already exists.")
            return
        self.courses[course_code] = Course(course_code, title, credits)

    def remove_course(self, course_code):
        if course_code in self.courses:
            del self.courses[course_code]
            self.records = [r for r in self.records if r[1].course_code != course_code]

    # --------------------------------
    # ENROLLMENT MANAGEMENT
    # --------------------------------
    def enroll(self, student_id, course_code, grade=None):
        if student_id not in self.students:
            print("Student not found.")
            return
        if course_code not in self.courses:
            print("Course not found.")
            return

        student = self.students[student_id]
        course = self.courses[course_code]
        self.records.append((student, course, grade))

    def assign_grade(self, student_id, course_code, grade):
        for i, (stu, crs, _) in enumerate(self.records):
            if stu.student_id == student_id and crs.course_code == course_code:
                self.records[i] = (stu, crs, grade)
                return
        print("Enrollment not found.")

    # --------------------------------
    # GPA CALCULATION
    # --------------------------------
    def calculate_gpa(self, student_id):
        total_points = 0
        total_credits = 0

        for stu, crs, grade in self.records:
            if stu.student_id == student_id and grade is not None:
                total_points += grade * crs.credits
                total_credits += crs.credits

        if total_credits == 0:
            return None  # No grades yet

        gpa = total_points / total_credits
        return round(gpa, 2)

    # --------------------------------
    # CSV EXPORT
    # --------------------------------
    def export_csv(self, filename="enrollments.csv"):
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Student ID", "Student Name", "Course", "Grade"])

            for student, course, grade in self.records:
                writer.writerow([student.student_id, student.name, course.course_code, grade])

        print("Exported to", filename)

    # --------------------------------
    # DISPLAY FUNCTIONS
    # --------------------------------
    def show_students(self):
        for stu in self.students.values():
            print(stu)

    def show_courses(self):
        for crs in self.courses.values():
            print(crs)

    def show_enrollments(self):
        for stu, crs, grade in self.records:
            print(f"{stu.name} → {crs.title} (Grade: {grade})")


# ---------------------------------------------------------
# MENU-DRIVEN CLI
# ---------------------------------------------------------
def menu():
    system = Enrollment()

    while True:
        print("\n===== STUDENT & COURSE MANAGEMENT =====")
        print("1. Add Student")
        print("2. Add Course")
        print("3. Enroll Student")
        print("4. Assign Grade")
        print("5. Show Students")
        print("6. Show Courses")
        print("7. Show Enrollments")
        print("8. Calculate GPA")
        print("9. Export CSV")
        print("0. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            sid = input("Student ID: ")
            name = input("Name: ")
            email = input("Email: ")
            system.add_student(sid, name, email)

        elif choice == "2":
            code = input("Course Code: ")
            title = input("Course Title: ")
            credits = int(input("Credits: "))
            system.add_course(code, title, credits)

        elif choice == "3":
            sid = input("Student ID: ")
            code = input("Course Code: ")
            system.enroll(sid, code)

        elif choice == "4":
            sid = input("Student ID: ")
            code = input("Course Code: ")
            grade = float(input("Grade: "))
            system.assign_grade(sid, code, grade)

        elif choice == "5":
            system.show_students()

        elif choice == "6":
            system.show_courses()

        elif choice == "7":
            system.show_enrollments()

        elif choice == "8":
            sid = input("Student ID: ")
            gpa = system.calculate_gpa(sid)
            if gpa is None:
                print("No grades yet.")
            else:
                print("GPA:", gpa)

        elif choice == "9":
            system.export_csv()

        elif choice == "0":
            print("Exiting program...")
            break
        else:
            print("Invalid option.")


# ---------------------------------------------------------
# AUTOMATED TESTS
# ---------------------------------------------------------
def run_tests():
    print("\nRunning automated tests...")

    system = Enrollment()

    # Add students
    system.add_student("1", "Asha", "asha@example.com")
    system.add_student("2", "Ben", "ben@example.com")
    system.add_student("3", "Chen", "chen@example.com")

    # Add courses
    system.add_course("CS101", "Intro to CS", 3)
    system.add_course("MA101", "Calculus I", 4)

    # Enroll and grade
    system.enroll("1", "CS101", 85)
    system.enroll("2", "CS101", 90)
    system.enroll("3", "MA101", 88)

    # GPA check
    print("GPA of Asha:", system.calculate_gpa("1"))   # Expect around 85

    # Export
    system.export_csv()

    print("Tests completed.\n")


# ---------------------------------------------------------
# MAIN
# ---------------------------------------------------------
if __name__ == "__main__":
    # You can uncomment either to run directly:
    
    # run_tests()
    menu()
