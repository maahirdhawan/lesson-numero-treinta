from abc import ABC, abstractmethod

class Animal(ABC):
    def move(self):
        pass
class Human(Animal):
    def move(self):
        print("I can walk")
class Snake(Animal):
    def move(self):
        print("I can crawl")

o1 = Human()
o1.move()
o2 = Snake()
o2.move()