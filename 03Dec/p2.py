import random 
class GenerateOtp:
    def __init__(self):
        self.otp  =  random.randint(100,999) 
class SendOTP:
    def __init__(self):
        print("Send mail into user : ")
class Register(GenerateOtp,SendOTP):
    def __init__(self):
        super().__init__()
        
user = Register()
