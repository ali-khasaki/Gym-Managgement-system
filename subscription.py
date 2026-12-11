class Subscription:
    def __init__(self, subscription_id, duration, price):
        self.subscription_id = subscription_id
        self.duration = duration
        self.price = price
        self.status = "Active"

    def get_info(self):
        return (f"Subscription ID: {self.subscription_id} | "
                f"Duration: {self.duration} | Price: {self.price} | "
                f"Status: {self.status}")

    def cancel(self):
        self.status = "Cancelled"

    def renew(self, new_duration, new_price):
        self.duration = new_duration
        self.price = new_price
        self.status = "Active"
