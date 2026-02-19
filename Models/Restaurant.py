from Models.AbstractItem import AbstractItem


class Restaurant(AbstractItem):
    def __init__(self, name, rating, location, offer):
        super().__init__(name, rating)
        self.Location = location
        self.Offer = offer
        self.__FoodMenus = []

    @property
    def FoodMenus(self):
        return self.__FoodMenus

    @FoodMenus.setter
    def FoodMenus(self, menus):
        self.__FoodMenus = menus

    def DisplayItem(self,start):
        print(f"{start}=>{self.Name}=>Rating: {self.Rating}")

