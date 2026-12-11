from models.subscription import Subscription


class Gym:
    """المنطق كله هنا. الـ GUI بتنادي على الدوال دي بس."""

    # الباقات المتاحة: الاسم -> السعر
    PLANS = {"1 Month": 300, "3 Months": 800, "6 Months": 1500, "12 Months": 2700}

    def __init__(self):
        self.members = []
        self.trainers = []
        self.__next_subscription_id = 1

    # ---------- Members ----------
    def add_member(self, member):
        if self.search_member(member.member_id):
            raise ValueError("فيه عضو بنفس الـ ID موجود بالفعل")
        self.members.append(member)

    def search_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                return member
        return None

    def delete_member(self, member_id):
        member = self.search_member(member_id)
        if member:
            self.members.remove(member)
            return True
        return False

    def update_member(self, member_id, new_membership_type):
        member = self.search_member(member_id)
        if member:
            member.membership_type = new_membership_type
            return True
        return False

    def view_members(self):
        return list(self.members)

    # ---------- Subscriptions ----------
    def subscribe_member(self, member_id, plan):
        member = self.search_member(member_id)
        if not member:
            raise ValueError("العضو مش موجود")
        if plan not in self.PLANS:
            raise ValueError("الباقة دي مش موجودة")
        price = self.PLANS[plan]
        if member.subscription:
            member.subscription.renew(plan, price)
        else:
            sub = Subscription(self.__next_subscription_id, plan, price)
            self.__next_subscription_id += 1
            member.set_subscription(sub)

    def cancel_subscription(self, member_id):
        member = self.search_member(member_id)
        if not member or not member.subscription:
            raise ValueError("العضو ده معندوش اشتراك")
        member.subscription.cancel()

    # ---------- Trainers ----------
    def add_trainer(self, trainer):
        if self.search_trainer(trainer.trainer_id):
            raise ValueError("فيه مدرب بنفس الـ ID موجود بالفعل")
        self.trainers.append(trainer)

    def search_trainer(self, trainer_id):
        for trainer in self.trainers:
            if trainer.trainer_id == trainer_id:
                return trainer
        return None

    def delete_trainer(self, trainer_id):
        trainer = self.search_trainer(trainer_id)
        if trainer:
            self.trainers.remove(trainer)
            return True
        return False

    def view_trainers(self):
        return list(self.trainers)
