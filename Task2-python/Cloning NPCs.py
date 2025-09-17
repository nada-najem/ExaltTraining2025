import copy 
class NPC: 
    def __init__(self, name, weapon):
         self.name = name 
         self.weapon = weapon 

    def clone_npc(self):
         return copy.deepcopy(self)

npc1 = NPC("Goblin", {"type": "club", "damage": 10}) 
npc2 = npc1.clone_npc()

npc2.name = "Goblin Clone"

print(npc2.name)

"""here use the PROTOTYPE PATTERN providing a way creating
 new objects by copying an existing objects """