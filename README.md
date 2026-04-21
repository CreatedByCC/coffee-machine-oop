![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![MIT License](https://img.shields.io/badge/License-MIT-green)
![100 Days of Code](https://img.shields.io/badge/100DaysOfCode-Day%2016-orange)

# ☕ Coffee Machine
A simple console‑based coffee machine simulation built in Python.
It uses object‑oriented programming to model the machine’s components, track resources, process payments, and prepare drinks.

## 💡 What I Learned
- How to structure a Python project using classes and objects  
- How different objects interact (Menu, CoffeeMaker, MoneyMachine)  
- Passing objects between methods instead of raw strings  
- Managing program flow with clear `if / elif / else` logic  
- Handling invalid input and resource checks gracefully  
- Keeping code modular, readable, and easy to extend

## 🧩 How It Works
1. The user selects a drink from the menu.  
2. The program looks up the drink and retrieves its ingredient requirements.  
3. The machine checks whether enough water, milk, and coffee are available.  
4. If resources are sufficient, the user is prompted to insert coins.  
5. The MoneyMachine calculates the total amount and checks if it covers the drink cost.  
6. If payment is successful, the machine deducts ingredients and “makes” the drink.  
7. The user can type `report` to view current resources or `off` to shut down the machine. 

## 📸 Example Output
```
What would you like? (espresso/latte/cappuccino): latte
Please insert coins.
How many quarters?: 10
How many dimes?: 0
How many nickles?: 0
How many pennies?: 0
Here is $0.0 in change.
Here is your latte ☕. Enjoy!

What would you like? (espresso/latte/cappuccino): report
Sorry that item is not available.
Water: 100ml
Milk: 58ml
Coffee: 76g
Money: $2.5

What would you like? (espresso/latte/cappuccino): latte
Sorry there is not enough water.
Sorry there is not enough 
```

## 🚀 How to Play
Run `main.py` in a Python environment and follow the prompts

## 📁 Files
- `main.py` — Runs the coffee machine program and handles user interaction  
- `menu.py` — Contains the `Menu` and `MenuItem` classes  
- `coffee_maker.py` — Manages machine resources and makes drinks  
- `money_machine.py` — Handles coin input, payment processing, and money tracking  

## 🙏 Acknowledgements
- Thanks to Dr. Angela Yu and the team behind the 100 Days of Code: Python Bootcamp for the original project structure and assets.
- This version was adapted and expanded by me as part of my creative developer-educator journey.
- Built with care to reinforce beginner-friendly logic and clean game design.

## 📄 License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for full details.
