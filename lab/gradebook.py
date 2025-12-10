import json
import statistics
from functools import wraps


class RoleError(Exception):
    pass
def require_role(*allowed_role):
    def decorator(func):
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            if self.role not in allowed_role:
                raise RoleError(f "access denied: {self.role} cannot use {func.__name__}")
            return func(self, *args, **kwargs)
        return wrapper
    return decorator

class Gradebook:
    def __init__(self,course_code,role="instructor"):
        self.course_code=course_code
        self.role=role
        self.students={}
        self.assignements={}
    
    @require_role("instructor","TA")
    def add_student(self,student_id):
        self.students.setdefault(student_id, {})

    @require_role("instructor")
    def add_assignment(self,name,weight=1.0):
        self.assignements[name]=weight
    
    @require_role("instructor","TA")
    def record_score(self,student_id,assignment, score):
        if assignment not in self.assignements:
            raise ValueError("Assignment not found")
        self.students.setdefault(student_id,{})
        self.students[student_id][assignment]=score

    def compute_final_grade(self, student_id):
        scores=self.students.get(student_id,{})
        if not in scores:
            return 0
        return sum(scores.values())/len(scores)

    def export_json(self,filename):
        data={
            "course_code": self.course_code,
            "role":self.role,
            "students":self.students,
            "assignments":self.assignements,

        }
        with open(filename, "w") as f:
            json.dump(data,f,indent=4)
        print(f "exported gradebook -> {filename}")
    
    @classmethod
    def load_json(cls, filename):
        with open(filename,'r') as f:
            data=json.load(f)
        gb=cls(data["course_code"], role=data.get("role","instructor"))
        gb.students=data["students"]
        gb.assignements=data["assignments"]
        return gb
    
class WeightedMixin:
    def compute_final_garde(self, student_id):
        scores=self.students.get(student_id,{})
        if not scores:
            return 0
        total_weight=sum(self.assignments.values())
        weighted_sum=sum(scores.get(a, 0)* w for a, w in self.assignments.items())
        return weighted_sum/total_weight

class CurvedMixin:
    def compute_final_grade(self,student_id):
        all_scores=[super().compute_final_grade(s) for s in self.students]
        max_scores=max(all_scores) if all_scores else 1
        base_scores=super().compute_final_grade(student_id)
        return (base_scores/max_scores)*100
    
class PassFailMixin:
    def compute_final_grade(self,studnet_id):
        score=super().compute_final_grade(studnet_id)
        return "p" if score >=60 else "F"
    
class WeigntedGradeBook(WeightedMixin,Gradebook):
    pass
class CurvedWeightedGradeBook(CurvedMixin,WeightedMixin,Gradebook):
    pass
class PassFailGradebook(PassFailMixin, Gradebook):
    pass

def export_gradebook_cli(gb, filename):
    gb.export_json(filename)


def import_gradebook_cli(filename):
    return Gradebook.load_json(filename)
