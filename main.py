from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

machine_on = True
coffee_machine = CoffeeMaker()
money = MoneyMachine()
drinks = Menu()

while machine_on:
    selection = input("What would you like? (espresso/latte/cappuccino): ").lower()

    if selection == "off":
        machine_on = False
    elif selection == "report":
        coffee_machine.report()
        money.report()
    else:
        drink_obj = drinks.find_drink(selection)
        if drink_obj:
            if coffee_machine.is_resource_sufficient(drink_obj):
                if money.make_payment(drink_obj.cost):
                    coffee_machine.make_coffee(drink_obj)
                    