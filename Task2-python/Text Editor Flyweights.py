class CharacterStyle:
    def __init__(self, font, size):
        self.font = font
        self.size = size

class Character:
    def __init__(self, char, style, pos):
        self.char = char
        self.style = style
        self.pos = pos

shared_style = CharacterStyle("Arial", 12)

chars = [Character(c, shared_style, i) for i, c in enumerate("hello world")]

""" i use FLYWEIT PATTERN  because in flywight class shared intrinsis 
and store extrinsicn Store outside extrinsic sata """

