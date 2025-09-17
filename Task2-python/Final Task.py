class OrderObserver():      
    def update(self,order):
        pass

class EmailNotification(OrderObserver):
    def update(self, order):
        if order.user.email_enabled:
            print(f"[Email] order {order.order_id} is change to {order.status}")

class SNSNotification(OrderObserver):
    def update(self, order):
        if order.user.sms_enabled:
          print(f"[SMS] Order {order.order_id} is change to {order.status} ")

class PushNotification(OrderObserver):
        def update(self, order):
            if order.user.push_enable:
                print(f"[Push] Order {order.order_id} is change to {order.status} ") 

class NOtificathionCommand:
        def __init__(self,order,observer):
             self.order = order
             self.observer = observer
           
        def excution(self):
            self.observer.update(self.order)


class OrederProcessor:
    
       def __init__(self,logger):
            self.history = []  
            self.redo_stack = []
            self.observers = []  
            self.logger = logger
            self.befor_processing = [] 
            self.after_processing = []

       def observers_add(self,observer):
            self.observers.append(observer)

       def observers_remove(self,observer):
            self.observers.remove(observer)
        
       def notify_observers(self,order):
            for observer in self.observers:
                 command = NOtificathionCommand(order,observer)
                 command.excution


       def add_before(self,process):
           self.befor_processing.append(process)

       def add_after(self,process):
           self.after_processing.append(process)

       def process_order(self,order): 
           for prossess in self.befor_processing:
                prossess(order)

           print(f"Processing order {order.order_id}")
           order.status = "processed"
           self.notify_observers(order)

           for process in self.after_processing:
                process(order)

       def logging_befor(order):
            print(f"[LOG] about processing order {order.order_id}")

       def logging_after(order):
           print(f"[LOG] finished processing order {order.order_id}")

       def change_status(self, order, new_status): 
         prev_status = order.status 
         order.status = new_status 
         self.history.append((order, prev_status))
         self.redo_stack.clear() 
         self.logger.log("INFO",f"Status is change into {new_status}")
         self.notify_observers(order)

       def undo_status(self):
         if self.history:
             order,prev = self.history.pop()
             self.redo_stack.append((order,order.status))
             order.status = prev 
             self.logger.log("INFO",f"Status is change into {prev}")
             self.notify_observers(order)


       def redo_status(self):
         if self.redo_stack:
             order,new = self.redo_stack.pop()
             self.redo_stack.append((order,order.status))
             order.status = new 
             self.logger.log("INFO",f"Status is change into {new}")
             self.notify_observers(order)

class logger:
    def __init__(self,levels):
        self.levels = levels
               
    def log(self, level, message):
        if level in self.levels: 
            print(f"[{level}] {message}")  
            

class OrderSystem:
    def __init__(self,processor):
        self.processor = processor

    def place_order(self,order):
        self.processor.process_order(order)

    def ship_order(self,order):
        self.processor.change_status(order,"Shipped")

    def undo(self):
        self.processor.undo_states()

    def redo(self):
        self.processor.redo_status()
        

class User:
    def __init__(self,name,email,sms,push):
        self.name = name
        self.email_enabled = email
        self.sms_enabled =sms
        self.push_enabled = push

class Order:
    def __init__(self,order,user):
        self.order_id = order
        self.user = user 
        self.status = "new status"

def main():
    user = User("Bob",True,False,True)

    order = Order(1001,user)

    loog = logger(["INFO"])

    processor = OrederProcessor(loog)

    processor.observers_add(EmailNotification())
    processor.observers_add(SNSNotification())
    processor.observers_add(PushNotification())

    processor.process_order(order) 
    processor.change_status(order, "Shipped") 
    processor.undo_status() 
    processor.redo_status()
    
if __name__ == "__main__": 
        main()

"""In the requirement to enable the user to manage their notification preferences, I used the observer pattern because
 specific notifications are sent via SMS, email, or push when the order status changes.
 In the requirement to implement flexible logging with importance levels,
 I did not use a specific pattern, but rather it was an assistant that handles specific messages.
 In the requirement to separate notification from network flow,
 and also in the requirement to process the request without hard-coding notifications
 I used the observer and command pattern because they combine request processing without the need for notifications.
In the requirement to encapsulate and notify state changes, and the requirement to support rollback/redo of state changes,
 I used the memento pattern because it preserves the internal state without exposing it to the outside world, as this requirement requires"""