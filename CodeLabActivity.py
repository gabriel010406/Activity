class Person: 
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"Hello, my name is {self.name}.")

class Student(Person): 
    def study(self):
        print(f"{self.name} is studying hard.")

print("--- 1. Single Inheritance Output ---")
student = Student("Gabrielle")
student.introduce()  
student.study()  
print("-" * 35)

class Flyable: 
    def __init__(self, flight_speed):
        self.flight_speed = flight_speed

    def fly(self):
        print(f"Flying at {self.flight_speed} km/h.")

class Swimmable:  
    def __init__(self, swim_depth):
        self.swim_depth = swim_depth

    def swim(self):
        print(f"Swimming at depth {self.swim_depth} meters.")

class Duck(Flyable, Swimmable):  
    def __init__(self, name, flight_speed, swim_depth):
        Flyable.__init__(self, flight_speed)
        Swimmable.__init__(self, swim_depth)
        self.name = name

    def quack(self):
        print(f"{self.name} says Quack!")
print("--- 2. Multiple Inheritance Output ---")
duck = Duck("Donald", 50, 5)
duck.quack()
duck.fly()  
duck.swim() 
print("-" * 35)

class Vehicle: 
    def __init__(self, max_speed):
        self.max_speed = max_speed
        print("Vehicle initialized.")

    def display_speed(self):
        print(f"Max speed: {self.max_speed} km/h.")

class Car(Vehicle): 
    def __init__(self, max_speed, color):
        super().__init__(max_speed)
        self.color = color

    def display_color(self):
        print(f"Color: {self.color}.")

class SportsCar(Car): 
    def __init__(self, max_speed, color, brand):
        super().__init__(max_speed, color) 
        self.brand = brand

    def drive(self):
        self.display_speed()    
        self.display_color()    
        print(f"Driving the {self.brand} Sports Car!")

print("--- 3. Multilevel Inheritance Output ---")
sports_car = SportsCar(300, "Red", "Ferrari")
sports_car.drive()
print("-" * 35)

class Animal: 
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclass must implement abstract method")

class Dog(Animal):  
    def role(self): 
        print(f"{self.name} is a good companion.")
    
    def speak(self):
        print(f"{self.name} barks.")

class Cat(Animal): 
    def role(self): 
        print(f"{self.name} is independent.")

    def speak(self):
        print(f"{self.name} meows.")

print("--- 4. Hierarchical Inheritance Output ---")
dog = Dog("Buddy")
cat = Cat("Whiskers")
dog.speak()
dog.role()
cat.speak()
cat.role()
print("-" * 35)

class Course:
    def __init__(self, course_name):
        self.course_name = course_name

    def display_course(self):
        print(f"Enrolled in: {self.course_name}.")

class GraduateStudent(Student, Course): 
    def __init__(self, name, course_name, thesis_title):
        
        Student.__init__(self, name)    
        Course.__init__(self, course_name) 
        self.thesis_title = thesis_title

    def thesis_info(self): 
        self.introduce()    
        self.display_course() 
        print(f"Working on thesis: '{self.thesis_title}'")

print("--- 5. Hybrid Inheritance Output ---")
grad_student = GraduateStudent("Gab", "Object Oriented Programming", "Optimizing Neural Networks")
grad_student.thesis_info()
print("-" * 35)