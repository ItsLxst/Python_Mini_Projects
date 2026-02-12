from coffee_maker import CoffeeMaker
from menu import Menu, MenuItem
from money_machine import MoneyMachine

coffeemaker = CoffeeMaker()
menu = Menu()
money_machine = MoneyMachine()


while True:

    user = input("What would you like? (espresso/ lattee/ cappuccino))")

    if user == "off":
        break
    elif user == "report":
        coffeemaker.report()
        money_machine.report()
    else:
        drink = menu.find_drink(user)
        if coffeemaker.is_drink(drink):
            if money_machine.make_payment(drink.cost):
                coffeemaker.make_coffee(drink)