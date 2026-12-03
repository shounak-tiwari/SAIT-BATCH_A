import random 
from email.message import EmailMessage
from datetime import datetime,timedelta
import smtplib

class OTP:
    def generate_otp(self):
        self.otp = random.randint(10000,99999)
        self.expiry = datetime.now() + timedelta(minutes=5)
        return self.otp
    
    def send_otp(self,receiver_email):
        sender_email = ""
        app_password = ""
        
        otp = self.generate_otp()
        msg = EmailMessage()
        msg["Subject"] = "Registration OTP"
        msg["From"] = sender_email
        msg["To"] = receiver_email
        
        msg.set_content(
            f"Your OTP : {otp}",
            "It is valid from 5 minuts "
        )
        
        try:
            server = smtplib.SMTP_SSL(
                "smtp.gmail.com",465
            )
            server.login(sender_email,app_password)
            server.send_message(msg)
            server.quit()
            return True 
        except Exception as e :
            print("Email error ",e)
            