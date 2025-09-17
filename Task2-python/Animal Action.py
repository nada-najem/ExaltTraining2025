class Animal:
    def animal_voice(self):
        pass

    def animal_move(self):
        pass

class Dog(Animal):
    def animal_voice(self):
         print("Dog says: Woof!")

    def animal_move(self):
        print("Dog runs in the yard")

class Cat(Animal) :
    def animal_voice(self):
         print("Cat says: Meow!")

    def animal_move(self):
        print("Cat climbs the tree.")

class Bird(Animal) :
    def animal_voice(self):
        print("Bird says: Tweet!") 

    def animal_move(self):
        print("Bird flies in the sky.")

class Fish(Animal) :
    def animal_voice(self):
         print("Fish says: Blub!") 

    def animal_move(self):
        print("Fish swims in the tank.")

class Cow(Animal) :
    def animal_voice(self):
         print("Cow says: Moo!") 

    def animal_move(self):
        print("Cow walking in the farm")

def handle_animal(animal_type):
    animals = {
        "dog" : Dog(),
        "cat" : Cat(),
        "brid" : Bird(),
        "fish" : Fish(),
        "cow" : Cow()  
    }
    animal_object = animals.get(animal_type.lower())
    animal_object = animals.get(animal_type.lower())
    print(f"{animal_object} voice:{animal_object.animal_voice()} and move:{animal_object.animal_move()}")

def main(): 
    while True: 
        animal = input("Enter an animal (dog/cat/bird/fish) or 'q' to quit: ") 
        if animal == "q": 
            break 
        handle_animal(animal)  
main()

"""In this problem, I used the STRATEGY PATTERN to solve the problem in that it eliminates the growth of conditional statements by 
replacing them with the principle of creating classes for each animal,
 and each animal behaves according to a specific strategy that we can determine by creating an entry with the name of an animal,
 and according to this name, it calls the object, which in turn contains the strategy of this animal."""

