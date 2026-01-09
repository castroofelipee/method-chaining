class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.name = restaurant_name
        self.type = cuisine_type

    def describe_restaurant(self):
        print(f"{self.name} with {self.type} type")
        return self

    def open_restaurant(self):
        print(f"{self.name} is open now!")
        return self


restaurant = Restaurant("Restaurant A", "Mexicana")
restaurant.describe_restaurant().describe_restaurant()  # Method Chaining
