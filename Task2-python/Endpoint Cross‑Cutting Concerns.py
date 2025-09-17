class Handler:
    def handle_request(self):
        pass 

class AuthHandler(Handler):
    def handle_request(self):
        print("Validating auth")

class rateLimitHandler(Handler):
    def handle_request(self):
      print("Checking rate limit")

class LoggingHandler(Handler):
    def handle_request(self):
        print("Logging request")

class ProcessingHandler(Handler):
    def handle_request(self):
        print("Processing request")

class HandlerDecorator(Handler):
    def __init__(self,handler):
        self._handler = handler

    def handle_request(self):
        self._handler.handle_request()


class AuthDecorator(HandlerDecorator):
    def handle_request(self):
        print("the decorater of auth : add auth event")

class RateLimitDecorator(HandlerDecorator):
    def handle_request(self):
        print("the decorater of rate limit : add rate limit event")

class LoggingDecorator(HandlerDecorator):
     def handle_request(self):
        print("the decorater of loggin : add loggin event")

class ProcessingDecorator(HandlerDecorator):
    def handle_request(self):
        print("the decorater of processing : add processing event")

def main():
  handler = ProcessingHandler()
  handler1 = AuthDecorator(handler)
  handler2 = RateLimitDecorator(handler)
  handler3 = LoggingDecorator(handler)

  handler1.handle_request()
  handler2.handle_request()
  handler3.handle_request()

main()


"""i use DECORATOR PATTERN to allows we add new behavior or some attrubite to object
without return and chainge basic class of this object"""


