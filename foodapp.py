from Controllers.MainMenu import MainMenu
from Models.User import User
from Models.UserManager import UserManager

class LoginSystem:

    def Login(self):
        mailid = input("Email Id: ")
        password = input("Password: ")

        user = UserManager.find_user(mailid, password)

        if user:
            print("Login successful")
            menu = MainMenu()
            menu.start()
        else:
            print("Invalid email or password")

    def Register(self):
        name = input("Name: ")
        mobile = int(input("Mobile No: "))
        mailid = input("Email Id: ")
        password = input("Password: ")

        user = User(name, mobile, mailid, password)
        UserManager.add_user(user)

        print("Registration successful")

    def Guest(self):
        print("Guest login successful")
        menu = MainMenu()
        menu.start()

    def Exit(self):
        print("Exiting...")
        exit()

    def Validateoption(self, option):
        getattr(self, option)()


class foodApp:
    LoginOptions = {1: "Login", 2: "Register", 3: "Guest", 4: "Exit"}

    @staticmethod
    def Init():
        print("<<Welcome To Online Food Ordering>>")

        loginSystem = LoginSystem()

        while True:
            for key in foodApp.LoginOptions:
                print(f"{key}. {foodApp.LoginOptions[key]}")

            try:
                choice = int(input("Enter choice: "))
                method = foodApp.LoginOptions[choice]
                loginSystem.Validateoption(method)
            except (ValueError, KeyError):
                print("Invalid input")