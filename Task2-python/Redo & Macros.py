class Document :
    def __init__(self):
        self.text=""

    def type_text(self,text): 
        self.text += text 
        
    
    def delete_text(self,count): 
        self.text = self.text[:-count]
    

class Command:
    def execute(self):
        pass 

    def undo(self):
        pass

class TextCommand(Command):
    def __init__(self,document,text):
        self.document = document
        self.text = text

    def execute(self):
        self.document.type_text(self.text)
    
    def undo(self):
        self.document.delete_text(self.text)

    def execute(self):
        self.document.type_text(self.text)

    def undo(self):
        self.document.delete_text(len(self.text))

class Macro(Command):
    def __init__(self):
        self.commands_list = []

    def add_command(self,command):
        self.commands_list.append(command)

    def execute(self):
        for command in self.commands_list:
           command.execute()

    def undo(self):
        for command in self.commands_list:
           command.undo()

doc = Document()
command_of_document = TextCommand(doc,"Hello")

document_macro = Macro()
document_macro.add_command(command_of_document)

document_macro.execute()
document_macro.undo()


"""here COMMAND PATTERN provide Wrap every user action in a Command object 
which allows  flexibility and ease in dealing with procedures through the macro.
 which in turn only calls for the procedure to be applied without the need to know how"""
