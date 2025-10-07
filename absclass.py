from abc import ABC,abstractmethod

class absclass(ABC):
    def printvalue(self,x):
        print("The value is" , x)

    @abstractmethod
    def task(self):
        print("I am in the class")
class child_class(absclass):
    def task(self):
        print("I am in the class")

obj1= child_class()
obj1.printvalue(99)
obj1.task()
