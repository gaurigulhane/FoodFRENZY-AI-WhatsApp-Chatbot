import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

class WhatsAppClient:
    def __init__(self):
        self.account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        self.auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        self.client = Client(self.account_sid, self.auth_token)
        self.from_number = os.getenv("TWILIO_WHATSAPP_NUMBER", "whatsapp:+14155238886")

    def send_message(self, to_number, body):
        try:
            message = self.client.messages.create(
                from_=self.from_number,
                body=body,
                to=to_number
            )
            return message.sid
        except Exception as e:
            print(f"Error sending WhatsApp message: {e}")
            return None

whatsapp_client = WhatsAppClient()
