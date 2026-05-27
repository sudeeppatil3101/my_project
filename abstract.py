from abc import ABC, abstractmethod 
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class dog(Animal):
    def sound(self):
        return"bhao" 
d=dog()
print(d.sound())       