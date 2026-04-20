class Notification():
    def __init__(self,  message, created_at):
        self.message = message
        self.created_at = created_at

    def __str__(self):
        return f"{self.created_at} - {self.message}"
    
    def send(self):
        print(f"Notification sent: {self}")


class EmailNotification(Notification):
    def __init__(self, message, created_at, recipient_email):
        super().__init__(message, created_at)
        self.recipient_email = recipient_email

    def send(self):
        print(f"Email sent: {self.recipient_email}: {self}")

class SMSNotification(Notification):
    def __init__(self, message, created_at, recipient_phone):
        super().__init__(message, created_at)
        self.recipient_phone = recipient_phone

    def send(self):
        print(f"SMS sent: {self.recipient_phone}: {self}")

class PushNotification(Notification):
    def __init__(self, message, created_at, recipient_device):
        super().__init__(message, created_at)
        self.recipient_device = recipient_device

    def send(self):
        print(f"Push notification sent: {self.recipient_device}: {self}")

#Aynı `send()` → farklı davranış - polymorfizm örneği

