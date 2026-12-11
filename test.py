from gym import Gym
from models.member import Member
from models.trainer import Trainer

g = Gym()
g.add_member(Member("Ali", 20, "01012345678", 1, "Basic"))
g.subscribe_member(1, "3 Months")
g.add_trainer(Trainer("Ahmed", 30, "01112345678", 10, "Fitness", 8000.0))
for m in g.view_members(): print(m.get_info())
for t in g.view_trainers(): print(t.get_info())
g.subscribe_member(1, "6 Months"); print(g.search_member(1).subscription.get_info())
g.cancel_subscription(1); print(g.search_member(1).subscription.get_info())
try: g.add_member(Member("Omar", 22, "01112345678", 1, "Basic"))
except ValueError as e: print("OK duplicate:", e)
print(g.delete_member(1), g.delete_trainer(10), g.view_members(), g.view_trainers())
