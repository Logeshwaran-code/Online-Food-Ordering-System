from Models.AbstractItem import AbstractItem


class FoodMenu(AbstractItem):
    def __init__(self, name):
        super().__init__(name)
        self.__FoodItems = []

    @property
    def FoodItems(self):
        return self.__FoodItems

    @FoodItems.setter
    def FoodItems(self, items):
        self.__FoodItems = items

    def DisplayItem(self,start):
        print(f"{start}=> {self.Name}")


