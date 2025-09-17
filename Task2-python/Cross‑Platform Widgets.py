class Button:
   def button_draw(self):
      pass
   
class ScrollbBar :
   def scrollBar_draw(self):
      pass


class WindowsButton(Button):
    def button_draw(self):
       print("Drawing Windows button")

class MacOSButton(Button):
    def button_draw(self):
      print("Drawing MacOS button")

class LinuxButton(Button):
    def button_draw(self):
       print("Drawing Linux button")

class MacOSScrollBar(ScrollbBar):
    def scrollBar_draw(self): 
      print("Drawing MacOS scrollbar")

class LinuxScrollBar(ScrollbBar):
    def scrollBar_draw(self): 
      print("Drawing Linux scrollbar")

class WindowsScrollBar(ScrollbBar):
    def scrollBar_draw(self): 
      print("Drawing Windows scrollbar")

class toolsFaCctory:
   def create_button(self):
      pass
   
   def create_scrollBar(self):
      pass
   
class WindowsToolsFactory(toolsFaCctory):
   def create_button(self):
      return WindowsButton()
   
   def create_scrollBar(self):
      return WindowsScrollBar()
   
class MacOSToolsFactory(toolsFaCctory):
    def create_button(self):
      return  MacOSButton()
   
    def create_scrollBar(self):
      return MacOSScrollBar()
   
class LinuxToolsFactory(toolsFaCctory):
   def create_button(self):
      return LinuxButton()
   
   def create_scrollBar(self):
      return LinuxScrollBar()
   
   
def draw_ui(tools_factory):
   button = tools_factory.create_button()
   scrollbBar = tools_factory.create_scrollBar()

   button.button_draw()
   scrollbBar.scrollBar_draw()

print("Windos Ui interface :")
draw_ui(WindowsToolsFactory())
print("\n")
print("MacOS Ui interface :")
draw_ui(MacOSToolsFactory())
print("\n")
print("Linux Ui interface :")
draw_ui(LinuxToolsFactory())



"""I select FACTORY PATTERN  because it provide one factory to every obarithing system 
with it Ui interface and it esey to add new system in future without changing the code """

