class Apple:
    def __init__(self):
        self.color = "red"
        self.flavor = "sweet"

app1 = Apple()
print(app1.color)
print(app1.flavor)

class Employee:
    salary_yearly = 12 
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary
        
    def __str__(self):
        return "{} is {} years old and earning {} dollars a month".format(self.name, self.age, self.salary)
    
    def yearly(self):
        return self.salary * self.salary_yearly
    
emp1 = Employee("junai", 32, 15000)
print(emp1.name, emp1.age, emp1.salary)
print(emp1)

emp2 = Employee("Talant", 43, 15000)

print(emp2.yearly())

    
    
        

