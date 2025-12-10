class Student:
    def __init__(self,student_id,name):
        self.id=student_id
        self.name=name
        self.notifications=[]
    
    def notify(self,message):
        self.notifications.append(message)


class Classroom:
    def __init__(self,class_id):
        self.class_id=class_id
        self.students=[]

    def add_students(self,student):
        self.students.append(student)

    def post_assignement(self,title):
        msg=f'New assignment posted : {title}'
        for  s in self.students:
            s.notify(msg)



s1=Student('S1','Alice')
c=Classroom('C1')
c.add_students(s1)
c.post_assignement('project 1')
print(s1.notifications)