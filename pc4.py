class Assessment:
    def __init__(self, name, max_score):
        self.name = name
        self.max_score = max_score

    def grade_percent(self, score):
        return (score / self.max_score) * 100


class Assignment(Assessment):
    def __init__(self, name, max_score, submission_date):
        super().__init__(name, max_score)
        self.submission_date = submission_date


class Exam(Assessment):
    def __init__(self, name, max_score, duration_minutes):
        super().__init__(name, max_score)
        self.duration_minutes = duration_minutes


class Gradebook:
    def __init__(self):
        self.records = {}   # student_id -> list of (Assessment, score, weight)

    def add_record(self, student_id, assessment, score, weight=1.0):
        self.records.setdefault(student_id, []).append((assessment, score, weight))

    def weighted_average(self, student_id):
        entries = self.records.get(student_id, [])
        if not entries:
            return None
        total_weight = sum(w for _, _, w in entries)
        weighted = sum(a.grade_percent(s) * w for a, s, w in entries)
        return weighted / total_weight
