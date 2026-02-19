from Controllers.FoodManager import FoodManager
from Models.Cart import Cart

class MainMenu:
    __Options = {
        1: "ShowRestaurants",
        2: "Logout"
    }

    def __init__(self):
        self.__FoodManager = FoodManager()

    def ShowRestaurants(self):
        for i, res in enumerate(self.__FoodManager.Restaurants, 1):
            res.DisplayItem(i)

        choice = int(input("Select the restaurant: "))
        res = self.__FoodManager.Restaurants[choice - 1]
        self.ShowFoodMenus(res.FoodMenus)

    def ShowFoodMenus(self, menus):
        print("\nFood Menus:")
        for i, menu in enumerate(menus, 1):
            menu.DisplayItem(i)

        choice = int(input("Select the menu: "))
        fooditems = menus[choice - 1].FoodItems
        self.ShowFooditems(fooditems)

    def ShowFooditems(self, fooditems):
        for i, fooditem in enumerate(fooditems, 1):
            fooditem.DisplayItem(i)

        choices = list(map(int, input("Choose items (eg: 1,2): ").split(',')))
        cart = Cart(items=fooditems, choices=choices)
        cart.ProcessOrder(fooditems)

    def Logout(self):
        print("Logged out")
        exit()

    def start(self):
        while True:
            for key in MainMenu.__Options:
                print(f"{key}. {MainMenu.__Options[key]}")

            try:
                choice = int(input("Enter choice: "))
                method = MainMenu.__Options[choice]
                getattr(self, method)()
            except (ValueError, KeyError):
                print("Invalid input")



