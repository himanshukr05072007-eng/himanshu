class student:

    def __init__(self,name,roll_no ,p,m,ph,e,c):
        self.name =name 
        self.roll_no =roll_no
        

        self.python = p
        self.math= m
        self.physics= ph
        self.english= e
        self.chemistry = c


    def total_marks(self):
        total = (self.python+ self.math+ self.physics+ self.english+ self.chemistry)
        return total

    def percentage(self):
        return (self.total_marks()/500)*100



s1 = student("himanshu", 101,  85, 90,80,75,70)

print(s1.name)
print(s1.roll_no)

print(s1.total_marks())
print(s1.percentage())

s2 = student("rahul", 102 ,92,80,85,92,70)

print(s2.name)
print(s2.roll_no)

print(s2.total_marks())
print(s2.percentage())
