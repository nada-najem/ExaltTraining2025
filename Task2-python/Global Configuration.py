import json


class Configuration:
    config_instance = None
    config_json_load = None

    def __new__(cls):
        if cls.config_instance is None:
            cls.config_instance = super().__new__(cls)
            print("Loading config…")
            
            with open("config.json", "r") as f:
                cls.config_json_load = json.load(f)
        return cls.config_instance
    
    def run(self, module_kind):
        return self.config_json_load.get(module_kind)

a = Configuration()
print(a.run("mode"))

b = Configuration()
print(b.run("mode"))



"""I used the SINGLETON PATTERN  because it solved the problem of each module downloading the same file,
 which weakens and wastes input and output operations. 
 This pattern ensures that there is a single instance shared by all modules and creates a global point of access to it."""