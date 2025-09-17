class PaymentGateways:
    def charge(self,amount):
        pass

class StripeGatway:
    def charging_stripe(self,amount):
        print(f"Charging ${amount} with Stripe")

class PaypalGetway:
    def processing_PayPal(self,amount):
        print(f"Processing ${amount} with PayPal")

class LocalGetway:
    def handling_local(self,amount):
        print(f"Handling ${amount} with LocalBankAPI")

class StripeAdapter(PaymentGateways):
    def __init__(self,strip):
        self.strip = strip

    def charge(self,amount):
        self.strip.charging_stripe(amount)

class PaypalAdapter(PaymentGateways):
    def __init__(self,strip):
        self.strip = strip

    def charge(self,amount):
        self.strip.processing_PayPal(amount)

class LocalAdapter(PaymentGateways):
    def __init__(self,strip):
        self.strip = strip

    def charge(self,amount):
        self.strip.handling_local(amount)

def process_payment(gateway, amount):
    gitway_types = {
        "stripe" : StripeAdapter(StripeGatway()),
        "paypal" : PaypalAdapter(PaypalGetway()),
        "local" : LocalAdapter(LocalGetway())
    }
    gateway = gitway_types.get(gateway.lower())
    gateway.charge(amount)

process_payment("stripe", 100)

"""i use ADAPTER DESIGN pattern to make existing getways warrped in common interface so
that i can use thim in sam way without changing the existing code"""


