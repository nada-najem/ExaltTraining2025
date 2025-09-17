class Cache: 
    def get(self, key):
         pass
class DB: 
    def fetch(self, table):
         pass 
class API:
     def call(self): 
        pass 
     
class MonolithFacade :
    def __init__(self):
        self.cache = Cache()
        self.db = DB()
        self.api = API()

    def common_scenarios(self):
         self.cache.get("user")
         self.db.fetch("users")
         self.api.call()

        

cenario = MonolithFacade()
cenario.common_scenarios()




""" here i use FACADE PATTERM because it hide complex details and just exposes what client need 
and this what the problem want by straightforward façade that covers common scenarios""" 