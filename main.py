class MenuItem:
    def __init__(self, name, water, milk, coffee, cost):
        self.name = name
        self.ingredients = {
            "water": water,
            "milk": milk,
            "coffee": coffee
        }
        self.cost = cost


class Menu:
    def __init__(self):
        self.menu = [
            MenuItem("espresso", 50, 0, 18, 1.5),
            MenuItem("latte", 200, 150, 24, 2.5),
            MenuItem("cappuccino", 250, 100, 24, 3.0)
        ]

    def get_items(self):
        return "/".join([item.name for item in self.menu])

    def find_drink(self, order_name):
        for item in self.menu:
            if item.name == order_name:
                return item
        return None


class MoneyMachine:
    COIN_VALUES = {
        "quarters": 0.25,
        "dimes": 0.10,
        "nickels": 0.05,
        "pennies": 0.01
    }

    def __init__(self):
        self.profit = 0.0

    def report(self):
        print(f"Money: ${self.profit:.2f}")

    def process_coins(self):
        print("Please insert coins.")
        total = 0
        for coin, value in self.COIN_VALUES.items():
            count = int(input(f"How many {coin}? "))
            total += count * value
        return round(total, 2)

    def make_payment(self, cost):
        payment = self.process_coins()
        if payment < cost:
            print("Sorry, that's not enough money. Money refunded.")
            return False
        if payment > cost:
            change = round(payment - cost, 2)
            print(f"Here is ${change:.2f} in change.")
        self.profit += cost
        return True


class CoffeeMachine:
    def __init__(self):
        self.resources = {
            "water": 1000,
            "milk": 1000,
            "coffee": 200
        }

    def report(self):
        print(f"Water: {self.resources['water']}ml")
        print(f"Milk: {self.resources['milk']}ml")
        print(f"Coffee: {self.resources['coffee']}g")

    def is_resource_sufficient(self, drink):
        for item in drink.ingredients:
            if drink.ingredients[item] > self.resources[item]:
                print(f"Sorry, there is not enough {item}.")
                return False
        return True

    def make_coffee(self, drink):
        for item in drink.ingredients:
            self.resources[item] -= drink.ingredients[item]
        print(f"Here is your {drink.name}. Enjoy!")


# ========== RUN THE PROGRAM ==========

menu = Menu()
coffee_machine = CoffeeMachine()
money_machine = MoneyMachine()

is_on = True

while is_on:
    options = menu.get_items()
    choice = input(f"What would you like? ({options}): ").lower()

    if choice == "off":
        is_on = False

    elif choice == "report":
        coffee_machine.report()
        money_machine.report()

    else:
        drink = menu.find_drink(choice)
        if drink:
            if coffee_machine.is_resource_sufficient(drink):
                if money_machine.make_payment(drink.cost):
                    coffee_machine.make_coffee(drink)
        else:
            print("Invalid drink choice.")
