class Handler:
    def __init__(self,next_handel):
        self.next = next_handel

    def validate_request(self,req):
        if self.next:
            return self.next.validate_request(req)
        return True
    
class AuthHandler(Handler):
    def validate_request(self,req):
        if not req.get("auth"): 
            return False
        return super().validate_request(req)
    

class RateHandler(Handler):
    def validate_request(self,req):
        if req.get("rate") > 100: 
            return False
        return super().validate_request(req)


class VirusHandler(Handler):
    def validate_request(self,req):
        if "virus" in req.get("content"): 
            return False
        return super().validate_request(req)
    
handler_chain = AuthHandler(RateHandler(VirusHandler(None)))
handler_request = {"auth":False , "rate":70 , "content":"virus"}
print(handler_chain.validate_request(handler_request))
    
"""here i use CHAIN OF RESPONSIBILITY PATTERN to split checks into independent handlers chained together
this make simplicity in validation steps"""