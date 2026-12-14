class StudentDetails:
    # id = 0
    # student_name =""
    # department = ""
    # marks = 0

    def __init__(self,id,studentName, dept, mark,ranks):
        self.id = id
        self.student_name = studentName
        self.department = dept
        self.marks = mark
        self.ranks = ranks

rankData =["A", "B","A"]
student1 = StudentDetails(1,"Vignesh", "EEE", 400, rankData)
print(student1.__dict__)

print(student1.student_name)
print(student1.ranks[1])
