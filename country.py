class india:
    def language(self):
        print("The national language of india is hindi")
    def capital(self):
        print("The capital of India is the National capital territory of Delhi")
    def type(self):
        print("India is no.1 #feelingproudindianarmy")
class Usa:
    def language(self):
        print("The national language of The USA is english")
    def capital(self):
        print("The capital of the Usa is the Washington District of Columbia")
    def type(self):
        print("The US is a lallu country")
obj1 = india()
obj2 = Usa()
for obj3 in (obj1,obj2):
    obj3.language()
    obj3.capital()
    obj3.type()
