import time
import csv
from functools import wraps
from datetime import datetime


# ============================================================
# Decorator
# ============================================================

def log_action(log_file="attendance.log"):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start = time.time()
            result = func(*args, **kwargs)
            duration = time.time() - start

            with open(log_file, "a") as f:
                f.write(f"[{datetime.now()}] Called {func.__name__} | "
                        f"Duration: {duration:.4f}s\n")

            return result
        return wrapper
    return decorator


# ============================================================
# Notification System
# ============================================================

class Notifications:
    def notify_absent(self, class_id, student_id):
        print(f"[NOTIFY] Student {student_id} is absent for class {class_id}")


# ============================================================
# Attendance Manager (Context Manager)
# ============================================================

class AttendanceManager:
    def __init__(self, class_id, instructor, log_file="attendance.log"):
        self.class_id = class_id
        self.instructor = instructor
        self.present_students = set()
        self.start_time = None
        self.end_time = None
        self.log_file = log_file
        self.notification = Notifications()

    def __enter__(self):
        self.start_time = time.time()
        with open(self.log_file, "a") as f:
            f.write("\n" + "=" * 60 + "\n")
            f.write(
                f"Session started for {self.class_id} by {self.instructor} "
                f"@ {datetime.now()}\n"
            )
        return self

    def __exit__(self, exc_type, exc, tb):
        self.end_time = time.time()
        duration = self.end_time - self.start_time

        with open(self.log_file, "a") as f:
            f.write(f"Students present: {sorted(self.present_students)}\n")
            f.write(f"Session duration: {duration:.2f}s\n")
            f.write(f"Session ended @ {datetime.now()}\n")
            f.write("=" * 60 + "\n")

        # Notify absent students
        enrolled = self.get_enrolled_students()
        for student in enrolled:
            if student not in self.present_students:
                self.notification.notify_absent(self.class_id, student)

        return False  # do not suppress exceptions

    # ---------------------------------------------------------
    @log_action()
    def mark_present(self, student_id):
        self.present_students.add(student_id)

    @log_action()
    def mark_absent(self, student_id):
        pass

    def get_enrolled_students(self):
        return ["5001", "5002", "5003", "5004"]

    # ---------------------------------------------------------
    def export_csv(self, filename="attendance_report.csv"):
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Class ID", "Instructor", "Present Students"])
            writer.writerow(
                [self.class_id, self.instructor, ", ".join(sorted(self.present_students))]
            )
        print(f"Exported to CSV: {filename}")


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":
    with AttendanceManager("ENG201", "Dr. Roy") as am:
        am.mark_present("5001")
        am.mark_present("5003")

    am.export_csv()

