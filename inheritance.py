class Employee:
    def __init__(self,emp_id,emp_name,salary):
        self.emp_id = emp_id
        self.emp_name=emp_name
        self.salary = salary

class Developer(Employee):
    def __init__(self, emp_id, emp_name, salary,techSkills):
        super().__init__(emp_id, emp_name, salary)
        self.techSkills = techSkills

class Manager(Employee):
    def __init__(self, emp_id, emp_name, salary,noOfTeams):
        super().__init__(emp_id, emp_name, salary)
        self.noOfTeams = noOfTeams

dev = Developer(1, "Deva", 12000, "Python")
print(dev.__dict__)

man = Manager(1, "Deva", 12000, 3)
print(man.__dict__)
