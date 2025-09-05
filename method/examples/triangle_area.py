class Triangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height
        
    def area(self):
        return 0.5 * self.base * self.height
    
    def __eq__(self, other):
        return self.base == other.base and self.height == other.height
    
    def __add__(self, other):
        return self.area() + other.area()
    

dict_triagle = {1: 5, 4: 5}

for keys, vals in dict_triagle.items():
    inst = Triangle(keys, vals)
    print(inst.area())

instance1 = Triangle(2, 4)
instance2 = Triangle(2, 5)
print(instance1 == instance2)

instance1 = Triangle(2, 4)
instance2 = Triangle(1, 4)
print(instance1 == instance2)
print(instance1 + instance2)

