class Shape:
    def draw(self):
        pass

class Rectangle(Shape):
    def draw(self): 
        print("Rectangle")

class Group(Shape):
    def __init__(self): 
        self.shapes = []

    def add_shape(self,shape):
        self.shapes.append(shape) 

    def draw(self): 
        for shape in self.shapes:
            shape.draw()


rectangle_shape = Rectangle()
group_of_shape = Group()

group_of_shape.add_shape(rectangle_shape)
group_of_shape.add_shape(rectangle_shape)

group_of_shape.draw()


"""i use COMPOSITE PATTERN because it make user don't worry whether an item is primitive or composite
it make he perform the same acthion to both  """


    