class Animal:
    def __init__(self,name,age=0):
        self.name=name
        self.age=age
        self.health=100
        self.happiness=100

    def display_info(self):
        print(f"{self.__class__.__name__} - Name: {self.name} - Age: {self.age}  - Health: {self.health} - Happiness: {self.happiness}")   
        return self
    
    def feed(self):
        self.health += 10
        self.happinese += 20
        return self
    
##############################################################

class Lion(Animal):
    def __init__(self, name, age=0):
        super().__init__(name,age)
        self.health = 90
        self.happiness = 80

    def feed(self):
        self.health += 10
        self.happiness +=10
        print(f"Lion {self.name} enjoyed the meal")    
        return self
    

class Bear(Animal):
    def __init__(self,name,age=0):
        super().__init__(name,age)
        self.health =85
        self.happiness =75

    def feed(self):
        self.happiness +=25
        self.health +=20
        print(f"Bear {self.name} enjoyed the meal")    
        return self       

class Monkey(Animal):
    def __init__(self,name,age=0):
        super().__init__(name,age)
        self.health = 60
        self.happiness =50

    def feed(self):
        self.health +=10
        self.happiness +=20
        return self

##################################################################

class Zoo:
    def __init__(self,zoo_name):
        self.zoo_name= zoo_name
        self.animals = []

    def add_animal(self,animal):
        self.animals.append(animal)
        print(f"{animal.__class__.__name__} whose name {animal.name} has been added to {self.zoo_name} zoo")
        return self
        

    def print_all_info(self):
        print("-"*30, self.zoo_name, "-"*30)
        for animal in self.animals:
            animal.display_info()

    def feed_all(self):
        print("Feedinf all the animals in the Zoo")
        for animal in self.animals:
            animal.feed()
        return self           



zoo1 = Zoo("John's Zoo")
lion = Lion("Simba")
monkey = Monkey("Rajah")
bear= Bear("Shere Khan")

zoo1.add_animal(lion)
zoo1.add_animal(monkey)
zoo1.add_animal(bear)
zoo1.add_animal(Lion("ss"))

zoo1.feed_all()
zoo1.print_all_info()
lion.feed(). display_info()