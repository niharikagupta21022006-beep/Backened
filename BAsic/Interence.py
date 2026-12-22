# class Animal:
#     def eat(self):
#         print("Animal is eating")

    
# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")

# d = Dog()
# d.eat()
# d.bark()

# class User:
#     def __init__(self,name):
#         self.name = name

# class Admin(User):
#     def __init__(self,name,role):
#         super().__init__(name)
#         self.role = role

# admin = Admin("Niharika","Super Admin")
# print(admin.name)

# class Notification:
#     def send(self):
#         print("Sending a notification")

# class EmailNotification(Notification):
#     def send(self):
#         print("Sending an Email")

# class SMSNotification(Notification):
#     def send(self):
#         print("Sending an SMS")
# notifications = [EmailNotification(), SMSNotification()]

# for notification in notifications:
#     notification.send()

from abc import ABC,abstractmethod

class Notification(ABC):
    @abstractmethod

    def send(self,message):
        pass

class EmailNotification(Notification):
    def send(self,message):
        print("Email:",message)

class SMSNotification(Notification):
    def send(self,message):
        print("SMS:",message)

e = EmailNotification()
s = SMSNotification()

e.send("Hi")
s.send("Hi")