from abc import ABC, abstractmethod

class Animal(ABC):

    def move(self):
        pass

class Human(Animal):
    def move(self):
        print("I can walk and run")

class snake(Animal):
    def move(self):
        print("I can crawl")

class Dog(Animal):
    def move(self):
        print("I can bark")

class lion(Animal):
    def move(self):
        print("I can roar")

r=Human()
r.move()
r=snake()
r.move()
r=Dog()
r.move()
r=lion()
r.move()