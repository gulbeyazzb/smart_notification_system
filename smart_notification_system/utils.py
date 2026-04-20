# - Rastgele bildirim mesajı üret
# - `random` kullan
# - Bildirim zamanını `datetime` ile ekle

import random
from datetime import datetime
from smart_notification_system.notifications import Notification

def generate_random_notification_message():
    messages = [
        "Your order has been shipped.",
        "You have a new message.",
        "Your password has been changed.",
        "A new friend request is available.",
        "Your account has been updated."
    ]
    return random.choice(messages)

def create_notification(message, created_at=None):
    if created_at is None:
        created_at = datetime.now()
    return Notification(message, created_at)