class StudentDetails:
    id = 0
    student_name =""
    department = ""
    marks = 0

student1 = StudentDetails()
student1.id = 1
student1.student_name = "Vignesh"
student1.department = "EEE"
student1.marks = 400
print(student1.__dict__)

student2 = StudentDetails()
student2.id = 2
student2.student_name ="Revanth"
student2.marks = 450
student2.department = "ECE"

print(student2.__dict__)