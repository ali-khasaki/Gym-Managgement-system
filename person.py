from abc import ABC, abstractmethod


class Person(ABC):
    """Abstract class: أي شخص في الجيم (عضو أو مدرب)."""

    def __init__(self, name, age, phone):
        self.__name = None
        self.__age = None
        self.__phone = None
        self.name = name      # بتعدي على الـ setter يعني بتتحقق
        self.age = age
        self.phone = phone

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("الاسم مينفعش يكون فاضي")
        self.__name = value.strip()

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("السن لازم يكون رقم صحيح أكبر من صفر")
        self.__age = value

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value):
        if not (isinstance(value, str) and value.isdigit() and len(value) == 11):
            raise ValueError("رقم التليفون لازم يكون 11 رقم")
        self.__phone = value

    @abstractmethod
    def get_info(self):
        pass
