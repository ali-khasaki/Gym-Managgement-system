from models.person import Person


class Member(Person):
    def __init__(self, name, age, phone, member_id, membership_type):
        super().__init__(name, age, phone)
        self.member_id = member_id
        self.membership_type = membership_type
        self.subscription = None          # بتتحط بـ set_subscription

    def set_subscription(self, subscription):
        self.subscription = subscription

    def get_info(self):
        info = (f"Member | ID: {self.member_id} | Name: {self.name} | "
                f"Age: {self.age} | Phone: {self.phone} | "
                f"Membership: {self.membership_type}")
        if self.subscription:
            info += " | " + self.subscription.get_info()
        return info
