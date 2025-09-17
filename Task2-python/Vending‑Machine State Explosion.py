class State:
   def insert_coin(self):
       pass
       
class IdiState:
    def insert_coin(self):
       print("You inserte the coin Successfully :)")
       return HasMnyState()

class HasMnyState:
    def insert_coin(self):
       print("Already has money")

class VendingMachine:
    def __init__(self): 
        self.state = IdiState()

    def insert_coin(self):
       self.state = self.state.insert_coin()


vending_machine = VendingMachine()
vending_machine.insert_coin()
vending_machine.insert_coin()

""" here i use STATE PATTERN because it so simple and encapsulation each state in its own class 
that make no need to use if and if else everywhere  """




