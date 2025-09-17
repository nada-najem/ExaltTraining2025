class Memento:
    def __init__(self,shape):
        self.shapes = shape.copy()


class Drawing: 
    def __init__(self): 
        self.shapes = []
        
    def save(self): 
        return self.shapes.copy() 
    
    def load(self, state):
        self.shapes = state

circle_drawing = Drawing()
circle_drawing.shapes.append("Circle")
circle_drawing.save()

circle_drawing.shapes.append("Rectangul")
circle_drawing.save()

print(circle_drawing.shapes)


"""here i use MEMENTO PATTERN because it allows to capture lighteight immutable snapshots memory 

and restore statte whithout exposing internals """