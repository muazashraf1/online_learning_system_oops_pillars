from abc import ABC, abstractmethod


class User:
    def __init__(self, name, email):
        self.name = name
        self.__email = email

    def get_role(self):
        return "General User"

    def get_profile(self):
        return {f" Name :{self.name}, Email: {self.__email} "}

    @abstractmethod
    def get_permission(self):
        pass
