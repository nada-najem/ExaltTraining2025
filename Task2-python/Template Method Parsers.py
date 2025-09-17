class Parser:
    def parser_load(self):
        print("Load")

    def parser_validate(self):
        pass
    
    def parser_transform(self):
        pass
    
    def parser_export(self):
        print("Export")

    def parsing_steps(self):
        self.parser_load()
        self.parser_validate()
        self.parser_transform()
        self.parser_export()
        
class CSVParser(Parser):
    def parser_load(self):
        print("Load")

    def parser_validate(self):
        print("Validate CSV")
    
    def parser_transform(self):
        print("Transform CSV")
    
    def parser_export(self):
        print("Export")

class XMLParser(Parser):
    def parser_load(self):
        print("Load")

    def parser_validate(self):
        print("Validate XML")
    
    def parser_transform(self):
        print("Transform XML")
    
    def parser_export(self):
        print("Export")


csv_parser = CSVParser()
print("CSV Parser Parsing Steps:")
csv_parser.parsing_steps()
print("\n")
xml_parser = XMLParser()
print("XML Parser Parsing Steps:")
xml_parser.parsing_steps()

""" int this problem i use TEMPLATE PATTERN because allows same steps of all parser
only validation and transform different based on parser kind  and keep step order """

