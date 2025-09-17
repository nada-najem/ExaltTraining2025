class Room:
   def broadcast(self,msg,sender): 
      pass
   
class ChatRoom(Room):
    def __init__(self):
        self.components = []

    def add_components(self,component):
        self.components.append(component)

    def broadcast(self, msg):
        print("Broadcast")


chat_room = ChatRoom()

chat_room.add_components("component A")
chat_room.add_components("component A")

chat_room.broadcast("Hi components")

"""i use MEDITOR PATTERN because components dont need to know about each other 
they only talk to mediator """


