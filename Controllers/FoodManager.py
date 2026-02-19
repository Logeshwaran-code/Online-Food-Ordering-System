from Models.FoodItem import FoodItem
from Models.FoodMenu import FoodMenu
from Models.Restaurant import Restaurant


class FoodManager:
    def __init__(self):
        self.Restaurants = self.PrepareRestaurants()

    def __PrepareFoodItems(self):
        item1 = FoodItem("Veg Biryani", 4, 150, "***")
        item2 = FoodItem("Chicken Biryani", 4.2, 200, "***")
        item3 = FoodItem("Parota", 4.3, 50, "***")
        item4 = FoodItem("Dosa", 4.5, 60, "***")
        item5 = FoodItem("Noodles", 3.8, 100, "***")
        return [item1, item2, item3, item4, item5]

    def __PrepareFoodMenus(self):
        foodItems = self.__PrepareFoodItems()

        menu1 = FoodMenu("Veg")
        menu1.FoodItems = [foodItems[0], foodItems[3]]

        menu2 = FoodMenu("Non-Veg")
        menu2.FoodItems = [foodItems[1], foodItems[2]]

        menu3 = FoodMenu("Chinese")
        menu3.FoodItems = [foodItems[4]]

        return [menu1, menu2, menu3]

    def PrepareRestaurants(self):
        foodMenus = self.__PrepareFoodMenus()

        res1 = Restaurant("A2B", 5, "Chennai", 10)
        res1.FoodMenus = [foodMenus[0]]

        res2 = Restaurant("Muniyandi Vilas", 4.6, "Bangalore", 20)
        res2.FoodMenus = [foodMenus[1]]

        res3 = Restaurant("KFC", 4.8, "Coimbatore", 15)
        res3.FoodMenus = [foodMenus[2]]

        return [res1, res2, res3]

    def FindRestaurants(self, name):
        for res in self.Restaurants:
            if res.Name.lower() == name.lower():
                return res
        return None

    def FindFoodItem(self, name):
        for res in self.Restaurants:
            for menu in res.FoodMenus:
                for item in menu.FoodItems:
                    if item.Name.lower() == name.lower():
                        return item
        return None



