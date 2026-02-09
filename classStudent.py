class StudentInfo:
    count = 0
    #class variable : static variable
    def __init__(self, name, age, student_id, dept):
        #declare member variable
        self.name = name
        self.dept = dept
        self.age = age
        self.student_id = student_id
        print("-----Student Information-----")
        StudentInfo.count += 1
        #function call
    def getInfo(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)
        print("Department:", self.dept)
#create objects
n = StudentInfo("Gauravi",21,"CS76","Computer Science")
n.getInfo()
n1 = StudentInfo("Tanu",21,"EX23","BCA")
n1.getInfo()
n2 = StudentInfo("Gunjan",20,"BA33","Extc")
n2.getInfo()
print("Total number of students:", StudentInfo.count)
