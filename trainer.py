from models.person import Person


class Trainer(Person):
    def __init__(self, name, age, phone, trainer_id, specialization, salary):
        super().__init__(name, age, phone)
        self.trainer_id = trainer_id
        self.specialization = specialization
        self.salary = salary

    def get_info(self):
        return (f"Trainer | ID: {self.trainer_id} | Name: {self.name} | "
                f"Age: {self.age} | Phone: {self.phone} | "
                f"Specialization: {self.specialization} | Salary: {self.salary}")
